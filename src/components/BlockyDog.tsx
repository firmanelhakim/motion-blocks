import React from 'react';
import {RBox, type V3} from '../kit/kit';

/**
 * BlockyDog.tsx — reddish-brown dog, modelled from a real reference photo
 * (studio profile of a Rhodesian Ridgeback, 2026-12-13): sleek athletic
 * body with deep chest and tucked belly, floppy darker ears hanging to jaw
 * level, black muzzle mask and nose, tan lower legs, small white chest
 * patch, long tail. Facing +z, feet on y = 0.
 * Same conventions as BlockyFish / BlockyTRex: pure function of t and
 * props, `walk` 0 = idle, 1 = full walk (1s cycle, diagonal leg pairs).
 * The tail wags in both idle and walk — this is the hyper dog.
 */
export const COLORS = {
  body: '#a8642f',
  dark: '#7c4520',
  tan: '#c98d54',
  cream: '#efe3d0',
  muzzle: '#2e2119',
  nose: '#1c1512',
  eye: '#241a12',
  white: '#f4f6f8',
};

const Eye: React.FC<{side: 1 | -1}> = ({side}) => (
  <group position={[side * 0.26, 0.12, 0.42]}>
    {/* Sclera barely shows on a dog — thin white rim */}
    <mesh position={[0, 0, 0.01]} rotation={[Math.PI / 2, 0, 0]} castShadow>
      <cylinderGeometry args={[0.12, 0.12, 0.05, 24]} />
      <meshStandardMaterial color={COLORS.white} roughness={0.4} />
    </mesh>
    {/* Dark brown eye */}
    <mesh position={[0, 0, 0.04]} rotation={[Math.PI / 2, 0, 0]}>
      <cylinderGeometry args={[0.105, 0.105, 0.04, 24]} />
      <meshStandardMaterial color={COLORS.eye} roughness={0.25} />
    </mesh>
    {/* Highlight */}
    <mesh position={[side * 0.04, 0.05, 0.07]} rotation={[Math.PI / 2, 0, 0]}>
      <cylinderGeometry args={[0.035, 0.035, 0.02, 12]} />
      <meshStandardMaterial color={COLORS.white} roughness={0.1} />
    </mesh>
  </group>
);

const Leg: React.FC<{
  x: number;
  z: number;
  swing: number;
  hind?: boolean;
}> = ({x, z, swing, hind = false}) => (
  <group position={[x, 1.05, z]} rotation={[swing, 0, 0]}>
    {hind && (
      /* Hind haunch — muscular thigh */
      <RBox size={[0.36, 0.9, 0.78]} color={COLORS.body} position={[0, 0.18, 0.04]} radius={0.15} />
    )}
    {/* Upper leg */}
    <RBox size={[0.32, 0.62, 0.37]} color={COLORS.body} position={[0, -0.31, 0]} radius={0.09} />
    {/* Tan lower leg */}
    <RBox size={[0.29, 0.52, 0.33]} color={COLORS.tan} position={[0, -0.78, 0]} radius={0.08} />
    {/* Paw with dark nail strip */}
    <RBox size={[0.32, 0.2, 0.48]} color={COLORS.tan} position={[0, -0.97, 0.06]} radius={0.07} />
    <RBox size={[0.3, 0.11, 0.07]} color={COLORS.muzzle} position={[0, -1.0, 0.29]} radius={0.03} />
  </group>
);

/** One tail segment; nested so the tail hangs with a gentle curve. */
const TailSeg: React.FC<{
  len: number;
  thick: number;
  color: string;
  curl: number;
  children?: React.ReactNode;
}> = ({len, thick, color, curl, children}) => (
  <group rotation={[curl, 0, 0]}>
    <RBox size={[thick, thick, len]} color={color} position={[0, 0, -len / 2 + thick * 0.35]} radius={thick * 0.34} />
    <group position={[0, 0, -len]}>{children}</group>
  </group>
);

export const BlockyDog: React.FC<{
  t?: number;
  duration?: number;
  position?: V3;
  rotation?: V3;
  scale?: number;
  /** 0 = idle, 1 = full walk. Default 0. */
  walk?: number;
}> = ({t = 0, duration = 3, position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, walk = 0}) => {
  const ph = (t / duration) * Math.PI * 2;
  const breathe = Math.sin(ph) * 0.025;
  const headYaw = Math.sin(ph * 0.5 + 0.8) * 0.14 * (1 - walk);
  // Happy wag, always on; faster and wider when walking.
  const wag = Math.sin(t * Math.PI * 2 * (1.7 + walk * 0.9)) * (0.34 + walk * 0.18);

  // Walk cycle: 1s loop, diagonal pairs.
  const wph = t * Math.PI * 2;
  const swingA = Math.sin(wph) * 0.42 * walk;
  const swingB = Math.sin(wph + Math.PI) * 0.42 * walk;
  const walkBob = walk * 0.05 * Math.abs(Math.sin(wph));
  const headBob = Math.sin(wph * 2) * 0.05 * walk;
  const earBounce = Math.abs(Math.sin(wph)) * 0.16 * walk + Math.sin(ph) * 0.03;

  return (
    <group position={position} rotation={rotation} scale={scale}>
      {/* Legs (outside the breathing body group so feet stay planted) */}
      <Leg x={-0.36} z={0.78} swing={swingA} />
      <Leg x={0.36} z={0.78} swing={swingB} />
      <Leg x={-0.38} z={-0.95} swing={swingB} hind />
      <Leg x={0.38} z={-0.95} swing={swingA} hind />

      <group position={[0, breathe + walkBob, 0]}>
        {/* Body */}
        <RBox size={[1.1, 1.05, 2.3]} color={COLORS.body} position={[0, 1.42, -0.15]} radius={0.14} />
        {/* Deep chest */}
        <RBox size={[1.05, 1.18, 0.82]} color={COLORS.body} position={[0, 1.36, 0.82]} radius={0.14} />
        {/* Tucked tan belly */}
        <RBox size={[1.12, 0.36, 2.0]} color={COLORS.tan} position={[0, 0.98, -0.28]} rotation={[0.06, 0, 0]} radius={0.1} />
        {/* White chest patch (reference marking) */}
        <RBox size={[0.58, 0.72, 0.16]} color={COLORS.cream} position={[0, 1.22, 1.2]} rotation={[0.18, 0, 0]} radius={0.06} />
        {/* Shoulder mass */}
        {([-1, 1] as const).map((side) => (
          <RBox key={side} size={[0.3, 0.8, 0.58]} color={COLORS.body} position={[side * 0.4, 1.32, 0.7]} radius={0.14} />
        ))}
        {/* Thick neck, angled up to the head */}
        <RBox size={[0.78, 0.95, 0.72]} color={COLORS.body} position={[0, 1.98, 1.02]} rotation={[0.48, 0, 0]} radius={0.13} />

        {/* Tail — long, hanging with a curve, wagging */}
        <group position={[0, 1.82, -1.28]} rotation={[0, wag, 0]}>
          <TailSeg len={0.5} thick={0.3} color={COLORS.body} curl={-0.42}>
            <TailSeg len={0.48} thick={0.26} color={COLORS.body} curl={-0.3}>
              <TailSeg len={0.46} thick={0.22} color={COLORS.body} curl={-0.12}>
                <TailSeg len={0.42} thick={0.18} color={COLORS.dark} curl={0.14} />
              </TailSeg>
            </TailSeg>
          </TailSeg>
        </group>

        {/* Head */}
        <group position={[0, 2.42 + headBob, 1.38]} rotation={[0, headYaw, 0]}>
          <RBox size={[0.82, 0.78, 0.85]} color={COLORS.body} position={[0, 0, 0]} radius={0.13} />
          {/* Snout */}
          <RBox size={[0.56, 0.52, 0.88]} color={COLORS.body} position={[0, -0.14, 0.72]} radius={0.1} />
          {/* Black muzzle mask */}
          <RBox size={[0.54, 0.46, 0.3]} color={COLORS.muzzle} position={[0, -0.18, 1.0]} radius={0.09} />
          {/* Nose */}
          <RBox size={[0.34, 0.26, 0.22]} color={COLORS.nose} position={[0, -0.02, 1.22]} radius={0.07} rough={0.4} />
          {/* Tan jaw */}
          <RBox size={[0.5, 0.24, 0.68]} color={COLORS.tan} position={[0, -0.44, 0.68]} radius={0.08} />
          <Eye side={-1} />
          <Eye side={1} />
          {/* Floppy ears — flat, darker, hanging to jaw level */}
          {([-1, 1] as const).map((side) => (
            <group key={side} position={[side * 0.4, 0.34, -0.04]} rotation={[earBounce, 0, side * 0.14]}>
              <RBox size={[0.17, 0.82, 0.54]} color={COLORS.dark} position={[side * 0.07, -0.4, 0]} radius={0.08} />
            </group>
          ))}
        </group>
      </group>
    </group>
  );
};
