import { useParams, useViewTransitionState } from 'react-router';
import { AtlasLink } from '@/components/AtlasLink';
import { CopyCommand } from '@/components/CopyCommand';
import { Arrow } from '@/components/Icons';
import { BetaBadge } from '@/components/BetaBadge';
import { SkillOrigins } from '@/components/SkillOrigins';
import { repository, skills, skillPath, sourceLabel, thirdPartyPath, thirdPartySkills, type Skill, type SkillLiveExample, type SkillScenario } from '@/data';
import { NotFound } from '@/pages/NotFound';

export function SkillReference() {
  const { id = '' } = useParams();
  const isTransitioning = useViewTransitionState(skillPath(id));
  const skill = skills.find((entry) => entry.id === id);
  if (!skill) return <NotFound />;
  const sourceDirectory = skill.sourceDirectory ?? (skill.optional ? 'creative-skills' : 'skills');
  const companions = thirdPartySkills.filter((companion) => companion.consumers.some((consumer) => consumer.skill === skill.id));
  const hasCompanions = companions.length > 0;

  return <article className="article" key={skill.id}>
    <header className="article-header">
      <h1 style={{ viewTransitionName: isTransitioning ? 'skill-title' : 'none', width: 'fit-content' }}>{skill.name}{skill.beta && <BetaBadge />}</h1>
      <p className="lead">{skill.intro}</p><code className="skill-id">{skill.id}</code>
    </header>
    <section><h2>When to use it</h2><p>{skill.use}</p></section>
    <section>
      <h2>How it works</h2>
      <p className="small-copy">With this skill selected, describe your task in your own words. Adapt these examples to your project.</p>
      <dl className="method-list">{skill.modes.map((mode) => <MethodItem key={mode.title} mode={mode} />)}</dl>
    </section>
    {skill.scenario && <Scenario scenario={skill.scenario} />}
    {skill.liveExample && <LiveExample example={skill.liveExample} />}
    <section><h2>Install</h2><CopyCommand command={`npx skills add ${repository} --skill ${skill.id}`} />
      <p className="small-copy">Install this package by name. Skills from other authors it works with are listed below.</p>
      {hasCompanions && <div className="companions">
        <h3>Works with</h3>
        <ul>{companions.map((companion) => <li key={companion.id}>
          <AtlasLink to={thirdPartyPath(companion.id)}>{companion.name}</AtlasLink>
          <span> from {sourceLabel(companion.source)}</span>
        </li>)}</ul>
      </div>}
    </section>
    <aside className="reference-note"><p>{skill.note}</p></aside>
    <SkillOrigins skill={skill} />
    <section className="reference-sources">
      <h2>Go to the source</h2>
      <a href={`${repository}/blob/main/${sourceDirectory}/${skill.id}/SKILL.md`}>Read the complete skill <Arrow /></a>
      <a href={`${repository}/blob/main/${sourceDirectory}/${skill.id}/SOURCE-MANIFEST.json`}>Source receipt <Arrow /></a>
    </section>
    <AtlasLink className="back-link" to="/#skills">Back to all skills</AtlasLink>
  </article>;
}

function MethodItem({ mode }: { mode: Skill['modes'][number] }) {
  const hasSample = Boolean(mode.image);

  return <div>
    <dt>{mode.title}</dt>
    <dd>
      {hasSample && <img className="method-sample" src={mode.image} alt={`${mode.title} sample`} loading="lazy" decoding="async" />}
      <p className="method-description">{mode.description}</p>
      <blockquote className="method-example"><span className="example-label">Try this</span><p>“{mode.example}”</p></blockquote>
    </dd>
  </div>;
}

function Scenario({ scenario }: { scenario: SkillScenario }) {
  return <section>
    <h2>{scenario.title}</h2>
    <p>{scenario.intro}</p>
    <ol className="scenario-list">{scenario.moments.map((moment) => <li key={moment.time}>
      <p className="scenario-meta"><time>{moment.time}</time> · {moment.method}</p>
      <p>{moment.story}</p>
      <p className="scenario-seeking"><span className="example-label">You’re looking for</span> {moment.seeking}</p>
    </li>)}</ol>
    <p className="scenario-rule">{scenario.rule}</p>
  </section>;
}

function LiveExample({ example }: { example: SkillLiveExample }) {
  return <section>
    <h2>{example.title}</h2>
    <p>{example.intro}</p>
    <a className="live-example-preview" href={example.url}>
      <img src={example.image} width={example.width} height={example.height} alt={example.alt} loading="lazy" decoding="async" />
    </a>
    <p>{example.result}</p>
    <a className="live-example-link" href={example.url}>{example.linkLabel} <Arrow /></a>
  </section>;
}
