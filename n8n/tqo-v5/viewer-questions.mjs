import {readFileSync} from 'node:fs';

export const questions = readFileSync(
  new URL('../../services/agents/viewer_questions.txt', import.meta.url), 'utf8'
).trim();
