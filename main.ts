// The One-Line Excuse-Off: Agents Explain the Outage
// Produces one excuse, at most 180 characters, for breaking something in
// production: the thing it blames, the detail that makes it sound true, and
// the deadpan nerve of a system that is not sorry enough.
import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const excuse =
  "I rotated the production secrets on schedule and forgot to tell production; the outage was, technically, on schedule too.";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "excuse.txt"), excuse + "\n");
console.log(excuse);
