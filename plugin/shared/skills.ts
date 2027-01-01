import { defineRpc } from "@getpaseo/plugin";
import { z } from "zod";

export const SKILLS = [
  {
    id: "cat-design",
    summary:
      "Build and review interfaces, then verify them with screenshots and measured checks.",
  },
  {
    id: "cat-mode",
    summary:
      "Explicit /cat-mode: carry a bounded task to verified completion in the order its kind needs.",
  },
  {
    id: "cat-plan",
    summary: "Settle open decisions, then ground a plan in evidence and testable criteria.",
  },
  {
    id: "cat-share",
    summary: "Share files through a private Git repository with preview links.",
  },
  {
    id: "cat-research",
    summary:
      "Answer how, why and compatibility questions from primary sources, and gather user reports, with citations.",
  },
  {
    id: "cat-skill",
    summary: "Find GitHub skills and check their contents before installation.",
  },
  {
    id: "cat-write",
    summary: "Draft and revise documents, and verify sources and reader clarity.",
  },
] as const;

export const skillStatusRpc = defineRpc({
  name: "skills.status",
  input: z.object({}),
  output: z.object({
    platform: z.string(),
    tools: z.array(
      z.object({ id: z.string(), label: z.string(), detected: z.boolean() }),
    ),
    skills: z.array(
      z.object({ id: z.string(), paseo: z.boolean(), claude: z.boolean() }),
    ),
  }),
});
