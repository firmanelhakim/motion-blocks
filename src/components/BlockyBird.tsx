import React from 'react';
import {RBox, type V3} from '../kit/kit';

/**
 * BlockyBird.tsx — eastern bluebird, modelled from a real reference photo
 * (perched profile, 2026-12-13): vivid cobalt-blue head, back, wings and
 * long tail; rusty-orange throat and breast fading to a white belly;
 * short thin black beak; dark round eye; thin dark legs. Facing +z,
 * feet on y = 0, perched upright posture.
 * Same conventions as BlockyFish / BlockyTRex: pure function of t and
 * props. `walk` 0 = perched idle, 1 = hopping. `fly` 0..1 blends the
 * body horizontal and flaps the wings (position is the story's job).
 */
export const COLORS = {
  blue: '#2b6fd4',
  blueDark: '#1d4f9e',
  bluePale: '#7fb0e8',
  breast: '#d96f32',
  belly: '#f4f1ea',
  beak: '#2a2d33',
  eye: '#14181d',
  white: '#f4f6f8',
};

const Eye: React.FC<{side: 1 | -1}> = ({side}) => (
  <group position={[side * 0.3, 0.1, 0.25]} rotation={[0, side * 0.55, 0]}>
    {/* All-dark bird eye with a single highlight */}
    <mesh position={[0, 0, 0.01]} rotation={[Math.PI / 2, 0, 0]} castShadow>
      <cylinderGeometry args={[0.115, 0.115, 0.05, 24]} />
      <meshStandardMaterial color={COLORS.eye} roughness={0.2} />
    </mesh>
    <mesh position={[side * 0.04, 0.045, 0.045]} rotation={[Math.PI / 2, 0, 0]}>
      <cylinderGeometry args={[0.035, 0.035, 0.02, 12]} />
      <meshStandardMaterial color={COLORS.white} roughness={0.1} />
    </mesh>
  </group>
);

const Foot: React.FC<{side: 1 | -1; tuck: number}> = ({side, tuck}) => (
  <group position={[side * 0.2, 0.46, 0.14]} rotation={[tuck * 1.35, 0, 0]} scale={1 - tuck * 0.25}>
    {/* Thin dark leg */}
    <RBox size={[0.09, 0.46, 0.09]} color={COLORS.beak} position={[0, -0.23, 0]} radius={0.03} />
    {/* Three forward toes + one back toe */}
    {[-0.55, 0, 0.55].map((ry) => (
      <RBox
        key={ry}
        size={[0.07, 0.06, 0.32]}
        color={COLORS.beak}
        position={[Math.sin(ry) * 0.13, -0.45, 0.13]}
        rotation={[0, ry, 0]}
        radius={0.025}
      />
    ))}
    <RBox size={[0.07, 0.06, 0.22]} color={COLORS.beak} position={[0, -0.45, -0.1]} radius={0.025} />
  </group>
);

export const BlockyBird: React.FC<{
  t?: number;
  duration?: number;
  position?: V3;
  rotation?: V3;
  scale?: number;
  /** 0 = perched idle, 1 = hopping. Default 0. */
  walk?: number;
  /** 0 = perched, 1 = flying (body horizontal, wings flapping). Default 0. */
  fly?: number;
}> = ({t = 0, duration = 3, position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, walk = 0, fly = 0}) => {
  const ph = (t / duration) * Math.PI * 2;
  const breathe = Math.sin(ph) * 0.015;
  // Quick, curious head turns (smooth-stepped sine), calmer when flying.
  const headYaw = Math.sin(ph * 1.5) * 0.42 * (1 - fly) * (1 - walk * 0.5);
  const headTilt = Math.sin(ph * 2.3 + 0.7) * 0.14 * (1 - fly);
  const tailFlick = Math.pow(Math.max(0, Math.sin(ph * 2 + 2.0)), 10) * 0.22 * (1 - fly);

  // Hop cycle: 0.5s hops when walk = 1.
  const hopPh = t * Math.PI * 2 * 2;
  const hopY = Math.abs(Math.sin(hopPh)) * 0.2 * walk * (1 - fly);
  const hopPitch = Math.sin(hopPh) * 0.16 * walk * (1 - fly);

  // Flight: wings flap ~6Hz, amplitude grows with fly; body goes horizontal.
  const flap = Math.sin(t * Math.PI * 2 * 6) * (0.12 + fly * 0.95);
  const wingOpen = 0.08 + walk * 0.18 + fly * 0.25;
  const bodyPitch = 0.38 + hopPitch + fly * 0.64;

  return (
    <group position={position} rotation={rotation} scale={scale}>
      <Foot side={-1} tuck={fly} />
      <Foot side={1} tuck={fly} />

      {/* Body group: perched tilt, hopping, or horizontal in flight */}
      <group position={[0, 0.92 + breathe + hopY, 0]} rotation={[bodyPitch, 0, 0]}>
        {/* Blue body */}
        <RBox size={[0.85, 1.15, 0.9]} color={COLORS.blue} position={[0, 0, 0]} radius={0.16} />
        {/* Rusty-orange breast */}
        <RBox size={[0.7, 0.88, 0.28]} color={COLORS.breast} position={[0, -0.06, 0.4]} radius={0.11} />
        {/* White lower belly */}
        <RBox size={[0.66, 0.42, 0.28]} color={COLORS.belly} position={[0, -0.5, 0.38]} radius={0.1} />

        {/* Folded wings, pivoting at the shoulder for flap/hop shuffle */}
        {([-1, 1] as const).map((side) => (
          <group
            key={side}
            position={[side * 0.43, 0.3, -0.02]}
            rotation={[0.3, 0, side * (wingOpen + flap)]}
          >
            <RBox size={[0.15, 0.85, 0.6]} color={COLORS.blue} position={[side * 0.04, -0.36, -0.1]} radius={0.06} />
            {/* Pale wing bar */}
            <RBox size={[0.16, 0.12, 0.54]} color={COLORS.bluePale} position={[side * 0.04, -0.26, -0.1]} radius={0.04} />
            {/* Dark flight-feather edge */}
            <RBox size={[0.16, 0.3, 0.56]} color={COLORS.blueDark} position={[side * 0.04, -0.68, -0.12]} radius={0.05} />
          </group>
        ))}

        {/* Long tail, angled down-back when perched, flicking at idle */}
        <group position={[0, -0.48, -0.38]} rotation={[-0.85 - tailFlick - fly * 0.3, 0, 0]}>
          <RBox size={[0.42, 0.13, 1.18]} color={COLORS.blue} position={[0, 0, -0.56]} radius={0.05} />
          <RBox size={[0.43, 0.14, 0.3]} color={COLORS.blueDark} position={[0, 0, -1.02]} radius={0.05} />
        </group>

        {/* Head — counter-rotated so it stays upright when perched */}
        <group position={[0, 0.74, 0.14]} rotation={[-bodyPitch + fly * 0.28, headYaw, headTilt]}>
          <RBox size={[0.72, 0.68, 0.72]} color={COLORS.blue} position={[0, 0, 0]} radius={0.15} />
          {/* Orange throat under the beak */}
          <RBox size={[0.5, 0.38, 0.16]} color={COLORS.breast} position={[0, -0.32, 0.34]} radius={0.08} />
          {/* Short thin black beak */}
          <mesh position={[0, -0.04, 0.56]} rotation={[Math.PI / 2 + 0.12, 0, Math.PI / 4]} scale={[1, 1, 0.72]} castShadow>
            <cylinderGeometry args={[0.02, 0.17, 0.46, 4]} />
            <meshStandardMaterial color={COLORS.beak} roughness={0.45} />
          </mesh>
          <Eye side={-1} />
          <Eye side={1} />
        </group>
      </group>
    </group>
  );
};
