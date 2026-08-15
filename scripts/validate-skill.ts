#!/usr/bin/env bun

import { existsSync, readFileSync } from "node:fs";
import { join, resolve } from "node:path";

const skillDir = resolve(process.argv[2] ?? "SKILLS/clickup-story");
const skillPath = join(skillDir, "SKILL.md");
const metadataPath = join(skillDir, "agents", "openai.yaml");

type YamlMapping = Record<string, unknown>;

function asYamlMapping(value: unknown, label: string): YamlMapping {
  if (typeof value !== "object" || value === null || Array.isArray(value)) {
    throw new Error(`${label} must be a YAML mapping`);
  }

  return value as YamlMapping;
}

if (!existsSync(skillPath) || !existsSync(metadataPath)) {
  throw new Error(`Missing SKILL.md or agents/openai.yaml in ${skillDir}`);
}

const skill = readFileSync(skillPath, "utf8");
const frontmatterMatch = skill.match(/^---\n([\s\S]*?)\n---\n/);

if (!frontmatterMatch) {
  throw new Error("SKILL.md must begin with YAML frontmatter");
}

const frontmatter = asYamlMapping(Bun.YAML.parse(frontmatterMatch[1]), "SKILL.md frontmatter");
const skillName = skillDir.split("/").pop();

if (typeof skillName !== "string" || frontmatter.name !== skillName) {
  throw new Error("Frontmatter name must match the skill directory name");
}

if (typeof frontmatter.description !== "string" || frontmatter.description.length < 1) {
  throw new Error("Frontmatter description is required");
}

const metadata = asYamlMapping(Bun.YAML.parse(readFileSync(metadataPath, "utf8")), "agents/openai.yaml");
const interfaceConfig = asYamlMapping(metadata.interface, "agents/openai.yaml interface");

const shortDescription = interfaceConfig.short_description;
if (typeof shortDescription !== "string" || shortDescription.length < 25 || shortDescription.length > 64) {
  throw new Error("interface.short_description must be 25–64 characters");
}

if (typeof interfaceConfig.default_prompt !== "string" || !interfaceConfig.default_prompt.includes(`$${frontmatter.name}`)) {
  throw new Error("interface.default_prompt must explicitly invoke the skill");
}

console.log(`Valid skill: ${frontmatter.name}`);
