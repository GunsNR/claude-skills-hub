import React from "react";
import { Composition } from "remotion";
import { Ad } from "./Ad";
import planJson from "./plan.json";
import { FORMATS, type FormatId, type Plan } from "./types";

const plan = planJson as unknown as Plan;

// Every format is registered so any of them can be rendered: Ad-10x17, Ad-9x16, Ad-4x5, Ad-1x1, Ad-16x9.
export const RemotionRoot: React.FC = () => (
  <>
    {(Object.keys(FORMATS) as FormatId[]).map((id) => (
      <Composition
        key={id}
        id={`Ad-${id}`}
        component={Ad}
        durationInFrames={Math.round(plan.meta.duration * plan.meta.fps)}
        fps={plan.meta.fps}
        width={FORMATS[id][0]}
        height={FORMATS[id][1]}
      />
    ))}
  </>
);
