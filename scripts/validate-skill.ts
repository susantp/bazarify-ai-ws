#!/usr/bin/env bun

import { existsSync, readFileSync } from "node:fs";
import { join, resolve } from "node:path";

const skillDir = resolve(process.argv[2] ?? "SKILLS/clickup-story");
const skillPath = join(skillDir, "SKILL.md");
const metadataPath = join(skillDir, "agents", "openai.yaml");

if (!existsSync(skillPath) || !existsSync(metadataPath)) {
  throw new Error(`Missing SKILL.md or agents/openai.yaml in ${skillDir}`);
}

const skill = readFileSync(skillPath, "utf8");
const frontmatterMatch = skill.match(/^---\n([\s\S]*?)\n---\n/);

if (!frontmatterMatch) {
  throw new Error("SKILL.md must begin with YAML frontmatter");
}

const frontmatter = Bun.YAML.parse(frontmatterMatch[1]);
if (typeof frontmatter !== "object" || frontmatter === null) {
  throw new Error("SKILL.md frontmatter must be a YAML mapping");
}

if (frontmatter.name !== skillDir.split("/").pop()) {
  throw new Error("Frontmatter name must match the skill directory name");
}

if (typeof frontmatter.description !== "string" || frontmatter.description.length < 1) {
  throw new Error("Frontmatter description is required");
}

const metadata = Bun.YAML.parse(readFileSync(metadataPath, "utf8"));
const interfaceConfig = metadata?.interface;
if (!interfaceConfig || typeof interfaceConfig !== "object") {
  throw new Error("agents/openai.yaml must define interface");
}

const shortDescription = interfaceConfig.short_description;
if (typeof shortDescription !== "string" || shortDescription.length < 25 || shortDescription.length > 64) {
  throw new Error("interface.short_description must be 25–64 characters");
}

if (typeof interfaceConfig.default_prompt !== "string" || !interfaceConfig.default_prompt.includes(`$${frontmatter.name}`)) {
  throw new Error("interface.default_prompt must explicitly invoke the skill");
}

console.log(`Valid skill: ${frontmatter.name}`);
