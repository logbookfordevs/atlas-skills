import { repository, site, stack } from '@/data';

const coreSkills = stack.sources.find((source) => source.source === repository)?.skills ?? [];

export const startPrompt = `Install Logbook Atlas for me, then give me a short tour.

1. Ask me which coding agents to install for, and whether to install globally or only in this project.
2. Install with Skills CLI (agent IDs are in \`npx skills add --help\`). If it fails, show me the error and stop:
npx skills add ${repository} --skill ${coreSkills.join(' ')} --agent <agents> <-g or -p> -y
3. From the installed skills' descriptions, explain in under 200 words what Atlas now helps me with: one line per kind of work, naming its skills, with one example request.
4. Tell me the easiest start: \`/atlas-mode <my task>\`.
5. Mention the recommended skills from other authors at ${site.origin}/#install-separately, which AFK can manage with Atlas: \`npx @logbookfordevs/afk install ${site.origin}/stack.json\`. Don't install them unless I ask.`;
