import assert from 'node:assert/strict';
import { test } from 'node:test';
import { dependencyRegistry } from './dependency-registry.mjs';

function fixture() {
  const dependency = { id: 'external', relationship: 'behavioral', required: true, condition: 'Selected path.' };
  return {
    composition: { version: 1, sources: [], workflows: [
      { id: 'atlas-fixture', entry: 'skills/atlas-fixture/SKILL.md', agent: 'skills/atlas-fixture/agents/openai.yaml', methods: [], dependencies: [dependency, { id: 'atlas-owned', relationship: 'behavioral', required: true, condition: 'Owned path.' }, { id: 'tool', relationship: 'tool' }] },
      { id: 'atlas-owned', entry: 'skills/atlas-owned/SKILL.md', agent: 'skills/atlas-owned/agents/openai.yaml', methods: [], dependencies: [{ ...dependency, required: false }] },
    ] },
    stack: { version: 1, sources: [{ name: 'Upstream', source: 'https://github.com/upstream/skills', skills: ['external'] }] },
  };
}

test('registry resolves stack sources, combines consumers and includes owned packages but excludes tools', () => {
  const { composition, stack } = fixture();
  const output = dependencyRegistry(composition, stack);
  assert.equal(output.length, 2);
  const external = output.find(dependency => dependency.id === 'external');
  assert.equal(external.consumers.length, 2);
  assert.equal(external.command, 'npx skills add https://github.com/upstream/skills --skill external');
  const owned = output.find(dependency => dependency.id === 'atlas-owned');
  assert.equal(owned.command, 'npx skills add https://github.com/logbookfordevs/atlas-skills --skill atlas-owned');
  assert.deepEqual(owned.consumers, [{ skill: 'atlas-fixture', required: true, condition: 'Owned path.' }]);
});

test('registry rejects missing, ambiguous and unsafe stack selections', () => {
  const { composition, stack } = fixture();
  assert.throws(() => dependencyRegistry(composition, { sources: [] }), /Missing dependency stack selection/);
  stack.sources.push({ ...stack.sources[0], source: 'https://github.com/other/skills' });
  assert.throws(() => dependencyRegistry(composition, stack), /Ambiguous stack skill/);
  stack.sources.pop();
  stack.sources[0].source += ';echo';
  assert.throws(() => dependencyRegistry(composition, stack), /Unsupported dependency source/);
});

test('independently installed optional packages expose owned dependencies with their loading conditions', () => {
  for (const base of ['utility-skills', 'creative-skills']) {
    const { composition, stack } = fixture();
    composition.workflows[0].directory = `${base}/atlas-fixture`;
    const output = dependencyRegistry(composition, stack);
    const owned = output.find(dependency => dependency.id === 'atlas-owned');
    assert.equal(owned.command, 'npx skills add https://github.com/logbookfordevs/atlas-skills --skill atlas-owned');
    assert.deepEqual(owned.consumers, [{ skill: 'atlas-fixture', required: true, condition: 'Owned path.' }]);
    assert.equal(output.length, 2);
    stack.sources.push({ name: 'Atlas', source: 'https://github.com/logbookfordevs/atlas-skills#reviewed', skills: ['atlas-owned'] });
    const selected = dependencyRegistry(composition, stack).find(dependency => dependency.id === 'atlas-owned');
    assert.equal(selected.source, stack.sources[1].source);
    composition.workflows[0].dependencies = [];
    assert.ok(!dependencyRegistry(composition, stack).some(dependency => dependency.id === 'atlas-owned'));
  }
});

test('core packages expose optional utility dependencies even when Core is the selected stack', () => {
  const { composition, stack } = fixture();
  composition.workflows[1].directory = 'utility-skills/atlas-owned';
  composition.workflows[0].dependencies[1].required = false;
  stack.sources.push({ name: 'Atlas Core', source: 'https://github.com/logbookfordevs/atlas-skills', skills: ['atlas-fixture'] });
  const owned = dependencyRegistry(composition, stack).find(dependency => dependency.id === 'atlas-owned');
  assert.equal(owned.command, 'npx skills add https://github.com/logbookfordevs/atlas-skills --skill atlas-owned');
  assert.deepEqual(owned.consumers, [{ skill: 'atlas-fixture', required: false, condition: 'Owned path.' }]);
});
