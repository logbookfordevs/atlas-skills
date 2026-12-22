import assert from 'node:assert/strict';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { homedir, tmpdir, userInfo } from 'node:os';
import { spawnSync } from 'node:child_process';
import { test } from 'node:test';
import { repositoryRoot } from './build-skills.mjs';

const scripts = join(repositoryRoot, 'utility-skills/showdown/scripts');
const skip = spawnSync('python3', ['--version']).status === 0 ? false : 'Python 3 is unavailable; the Showdown report tools require it.';
const username = userInfo().username;

function run(script, ...args) {
  return spawnSync('python3', [join(scripts, script), ...args], { encoding: 'utf8' });
}

function showdown(t, { links, files = {} }) {
  const work = mkdtempSync(join(tmpdir(), 'atlas-showdown-'));
  t.after(() => rmSync(work, { recursive: true, force: true }));
  const root = join(work, 'showdown');
  const write = (name, content) => {
    mkdirSync(dirname(join(root, name)), { recursive: true });
    writeFileSync(join(root, name), content);
  };

  const verdict = judge => ({
    stage: 'page', judge,
    rounds: { color: { A: 8, B: 6, winner: 'A' } },
    plants: { P1: { A: 'fixed', B: 'missed' } },
    ship: { pick: judge === 'G' ? 'A' : 'B' },
  });
  write('showdown.json', JSON.stringify({
    title: 'Left vs Right', event: 'Test', lede: 'Two contenders.',
    contenders: [{ id: 'left', name: 'Left' }, { id: 'right', name: 'Right' }],
    stages: [{ id: 'page', name: 'Page' }],
    rounds: [{ key: 'color', title: 'Color' }],
    evidence_locker: [{ title: 'Files', items: links }],
  }));
  write('map.json', JSON.stringify({ page: { A: 'left', B: 'right' } }));
  write('rulings.json', JSON.stringify({
    rounds: { color: { byStage: { page: { winner: 'left' } }, combined: 'left', confidence: 'high', why: 'Better.', rules: {} } },
  }));
  write('verdicts/verdict-page-G.json', JSON.stringify(verdict('G')));
  write('verdicts/verdict-page-M.json', JSON.stringify(verdict('M')));
  for (const [name, content] of Object.entries(files)) write(name, content);
  return { root, out: join(work, 'package') };
}

const embeddedText = page => JSON.parse(page.match(/<script type="application\/json" id="evidence-text">([\s\S]*?)<\/script>/)[1]);
const tree = root => readdirSync(root, { recursive: true, withFileTypes: true }).filter(entry => entry.isFile())
  .map(entry => join(entry.parentPath, entry.name).slice(root.length + 1)).sort();

test('Showdown reports mark evidence links for the viewer and carry their text', { skip }, t => {
  const notes = 'Uses {{TITLE}} and </script><b>markup</b>.\n';
  const { root } = showdown(t, {
    links: ['[page](runs/a/index.html) [notes](runs/a/NOTES.md) [site](https://example.com) [gone](runs/gone.md)'],
    files: { 'runs/a/index.html': '<h1>A</h1>', 'runs/a/NOTES.md': notes },
  });

  const built = run('build-report.py', root);
  assert.equal(built.status, 0, built.stderr);
  assert.match(built.stderr, /runs\/gone\.md/);

  const page = readFileSync(join(root, 'index.html'), 'utf8');
  assert.match(page, /<a href="runs\/a\/index\.html" data-view="page">/);
  assert.match(page, /<a href="runs\/a\/NOTES\.md" data-view="text">/);
  assert.match(page, /<a href="https:\/\/example\.com">/);
  assert.deepEqual(embeddedText(page), { 'runs/a/NOTES.md': notes });
});

test('Showdown packages carry what linked pages load, scrubbed, and leave the evidence alone', { skip }, t => {
  const files = {
    'runs/a/index.html': `<link rel="stylesheet" href="css/site.css"><img src="img/one.png?v=2" srcset="img/one.png 1x, img/two.png 2x">
<a href="NOTES.md">notes</a><script src="js/site.js"></script><!-- ${username} -->`,
    'runs/a/css/site.css': '@import "more.css"; body { background: url("../img/back.svg") }',
    'runs/a/css/more.css': '@font-face { src: url(../fonts/face.woff2) }',
    'runs/a/js/site.js': "// don't pair this quote\nconst a = `img/scene-${name}.webp`, b = 'img/' + kind + '.gif'; load('img/three.jpg');",
    'runs/a/NOTES.md': `Read ${homedir()}/skills/SKILL.md as ${username}.\n${username}@host\n`,
    'runs/a/img/unrelated.bin': Buffer.from([0xff, 0xfe, 0x00]),
    'runs/a/fonts/OFL.txt': 'License',
    'runs/a/private.txt': 'never referenced',
  };
  for (const name of ['one.png', 'two.png', 'three.jpg', 'scene-day.webp', 'dot.gif']) files[`runs/a/img/${name}`] = Buffer.from([0xff, 0xd8, 0x00]);
  files['runs/a/img/back.svg'] = '<svg xmlns="http://www.w3.org/2000/svg"/>';
  files['runs/a/fonts/face.woff2'] = Buffer.from([0xff, 0x00]);
  const { root, out } = showdown(t, { links: ['[page](runs/a/index.html) [notes](runs/a/NOTES.md#top)'], files });
  assert.equal(run('build-report.py', root).status, 0);
  const before = tree(root).map(name => [name, readFileSync(join(root, name), 'base64')]);

  const packaged = run('package-report.py', root, out);
  assert.equal(packaged.status, 0, packaged.stderr);
  assert.deepEqual(tree(root).map(name => [name, readFileSync(join(root, name), 'base64')]), before);

  const expected = ['index.html', 'runs/a/NOTES.txt', 'runs/a/css/more.css', 'runs/a/css/site.css', 'runs/a/fonts/OFL.txt', 'runs/a/fonts/face.woff2',
    'runs/a/img/back.svg', 'runs/a/img/dot.gif', 'runs/a/img/one.png', 'runs/a/img/scene-day.webp', 'runs/a/img/three.jpg', 'runs/a/img/two.png',
    'runs/a/index.html', 'runs/a/js/site.js'].sort();
  assert.deepEqual(tree(out), expected);
  assert.deepEqual(JSON.parse(packaged.stdout).files.map(file => file.as).sort(), expected);

  const page = readFileSync(join(out, 'index.html'), 'utf8');
  const notes = readFileSync(join(out, 'runs/a/NOTES.txt'), 'utf8');
  assert.match(page, /href="runs\/a\/NOTES\.txt#top" data-view="text"/);
  assert.deepEqual(embeddedText(page), { 'runs/a/NOTES.txt': notes });
  assert.match(notes, /^Read ~\/skills\/SKILL\.md/);
  assert.match(readFileSync(join(out, 'runs/a/index.html'), 'utf8'), /<a href="NOTES\.txt">/);
  assert.ok(!notes.includes(homedir()));
  assert.match(packaged.stderr, /runs\/a\/NOTES\.txt: home folder/);
});

test('Showdown packaging refuses missing links, oversized packages and occupied folders', { skip }, t => {
  const missing = showdown(t, { links: ['[gone](runs/gone.md) [outside](../secret.txt)'] });
  assert.equal(run('build-report.py', missing.root).status, 0);
  const broken = run('package-report.py', missing.root, missing.out);
  assert.equal(broken.status, 1);
  assert.match(broken.stderr, /runs\/gone\.md[\s\S]*\.\.\/secret\.txt/);
  assert.ok(!existsSync(missing.out));

  const images = Array.from({ length: 256 }, (_, i) => `i/${i}.svg`);
  const crowded = showdown(t, {
    links: ['[page](a.html)'],
    files: { 'a.html': images.map(src => `<img src="${src}">`).join(''), ...Object.fromEntries(images.map(src => [src, '<svg/>'])) },
  });
  assert.equal(run('build-report.py', crowded.root).status, 0);
  const oversized = run('package-report.py', crowded.root, crowded.out);
  assert.equal(oversized.status, 1);
  assert.match(oversized.stderr, /limit is 256/);
  assert.ok(!existsSync(crowded.out));

  const occupied = run('package-report.py', crowded.root, crowded.root);
  assert.equal(occupied.status, 1);
  assert.match(occupied.stderr, /already has content/);
});
