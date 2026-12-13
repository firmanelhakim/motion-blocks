import React from 'react';
import {RBox, type V3} from '../kit/kit';

/**
 * BlockyCat.tsx — silver tabby cat, modelled from a real reference photo
 * (studio profile of a silver classic tabby, 2026-12-13): bold dark flank
 * stripes over silver-grey, cream chest/belly/muzzle, pink nose and inner
 * ears, green eyes with vertical slit pupils, long ringed tail held high
 * with the tip curving forward. Facing +z, feet on y = 0.
 * Same conventions as BlockyFish / BlockyTRex: pure function of t and
 * props, `walk` 0 = idle, 1 = full walk (1s cycle, diagonal leg pairs).
 */
export const COLORS = {
  body: '#9aa3ab',
  stripe: '#4b5257',
  cream: '#e8e2d4',
  pink: '#e58aa5',
  iris: '#7fae4c',
  pupil: '#151a1e',
  white: '#f4f6f8',
};

const Eye: React.FC<{side: 1 | -1}> = ({side}) => (
  <group position={[side * 0.24, 0.08, 0.4]}>
    {/* White sclera */}
    <mesh position={[0, 0, 0.01]} rotation={[Math.PI / 2, 0, 0]} castShadow>
      <cylinderGeometry args={[0.165, 0.165, 0.05, 24]} />
      <meshStandardMaterial color={COLORS.white} roughness={0.4} />
    </mesh>
    {/* Green iris */}
    <mesh position={[0, 0, 0.04]} rotation={[Math.PI / 2, 0, 0]}>
      <cylinderGeometry args={[0.135, 0.135, 0.04, 24]} />
      <meshStandardMaterial color={COLORS.iris} roughness={0.35} />
    </mesh>
    {/* Vertical slit pupil — the cat tell */}
    <RBox size={[0.05, 0.19, 0.04]} color={COLORS.pupil} position={[0, 0, 0.065]} radius={0.015} rough={0.25} />
    {/* Highlight */}
    <mesh position={[side * 0.05, 0.06, 0.085]} rotation={[Math.PI / 2, 0, 0]}>
      <cylinderGeometry args={[0.04, 0.04, 0.02, 12]} />
      <meshStandardMaterial color={COLORS.white} roughness={0.1} />
    </mesh>
  </group>
);

const Ear: React.FC<{side: 1 | -1; twitch: number}> = ({side, twitch}) => (
  <group position={[side * 0.3, 0.36, -0.04]} rotation={[-0.12, 0, side * -0.16 - side * twitch]}>
    {/* Triangular ear: 4-sided pyramid, squashed front-to-back */}
    <mesh position={[0, 0.26, 0]} rotation={[0, Math.PI / 4, 0]} scale={[1, 1, 0.55]} castShadow>
      <cylinderGeometry args={[0.02, 0.31, 0.56, 4]} />
      <meshStandardMaterial color={COLORS.body} roughness={0.65} />
    </mesh>
    {/* Pink inner ear */}
    <mesh position={[0, 0.2, 0.1]} rotation={[0, Math.PI / 4, 0]} scale={[0.62, 0.72, 0.3]}>
      <cylinderGeometry args={[0.02, 0.31, 0.56, 4]} />
      <meshStandardMaterial color={COLORS.pink} roughness={0.6} />
    </mesh>
  </group>
);

const Leg: React.FC<{
  x: number;
  z: number;
  swing: number;
  hind?: boolean;
}> = ({x, z, swing, hind = false}) => (
  <group position={[x, 0.95, z]} rotation={[swing, 0, 0]}>
    {hind && (
      /* Hind haunch — the thigh mass above the hind leg */
      <RBox size={[0.32, 0.68, 0.64]} color={COLORS.body} position={[0, 0.14, 0.02]} radius={0.14} />
    )}
    <RBox size={[0.24, 0.95, 0.27]} color={COLORS.body} position={[0, -0.475, 0]} radius={0.07} />
    {/* Tabby leg bands */}
    <RBox size={[0.26, 0.12, 0.29]} color={COLORS.stripe} position={[0, -0.38, 0]} radius={0.04} />
    <RBox size={[0.26, 0.12, 0.29]} color={COLORS.stripe} position={[0, -0.64, 0]} radius={0.04} />
    {/* Cream paw */}
    <RBox size={[0.27, 0.18, 0.38]} color={COLORS.cream} position={[0, -0.86, 0.05]} radius={0.06} />
  </group>
);

/** One tail segment; nested so the tail arcs up and the tip curls forward. */
const TailSeg: React.FC<{
  len: number;
  thick: number;
  color: string;
  curl: number;
  children?: React.ReactNode;
}> = ({len, thick, color, curl, children}) => (
  <group rotation={[curl, 0, 0]}>
    <RBox size={[thick, thick, len]} color={color} position={[0, 0, -len / 2 + thick * 0.35]} radius={thick * 0.32} />
    <group position={[0, 0, -len]}>{children}</group>
  </group>
);

export const BlockyCat: React.FC<{
  t?: number;
  duration?: number;
  position?: V3;
  rotation?: V3;
  scale?: number;
  /** 0 = idle, 1 = full walk. Default 0. */
  walk?: number;
}> = ({t = 0, duration = 3, position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, walk = 0}) => {
  const ph = (t / duration) * Math.PI * 2;
  const breathe = Math.sin(ph) * 0.02;
  const headYaw = Math.sin(ph * 0.5) * 0.16 * (1 - walk);
  const earTwitch = Math.pow(Math.max(0, Math.sin(ph * 3 + 1.2)), 24) * 0.22;

  // Walk cycle: 1s loop, diagonal pairs (front-left + hind-right together).
  const wph = t * Math.PI * 2;
  const swingA = Math.sin(wph) * 0.45 * walk;
  const swingB = Math.sin(wph + Math.PI) * 0.45 * walk;
  const walkBob = walk * 0.045 * Math.abs(Math.sin(wph));
  const tailSway = Math.sin(ph) * 0.14 + Math.sin(wph) * 0.1 * walk;

  return (
    <group position={position} rotation={rotation} scale={scale}>
      {/* Legs (outside the breathing body group so feet stay planted) */}
      <Leg x={-0.32} z={0.62} swing={swingA} />
      <Leg x={0.32} z={0.62} swing={swingB} />
      <Leg x={-0.34} z={-0.86} swing={swingB} hind />
      <Leg x={0.34} z={-0.86} swing={swingA} hind />

      <group position={[0, breathe + walkBob, 0]}>
        {/* Body */}
        <RBox size={[0.95, 0.85, 2.05]} color={COLORS.body} position={[0, 1.12, -0.18]} radius={0.12} />
        {/* Chest */}
        <RBox size={[0.9, 0.9, 0.72]} color={COLORS.body} position={[0, 1.1, 0.72]} radius={0.12} />
        {/* Cream belly / chest underside */}
        <RBox size={[0.97, 0.38, 2.1]} color={COLORS.cream} position={[0, 0.82, -0.1]} radius={0.1} />
        {/* Flank stripes (wrap bands, stopping above the cream belly) */}
        {[0.45, -0.02, -0.5, -0.95].map((z) => (
          <RBox key={z} size={[0.99, 0.68, 0.17]} color={COLORS.stripe} position={[0, 1.23, z]} radius={0.06} />
        ))}
        {/* Dark spine stripe */}
        <RBox size={[0.34, 0.12, 2.1]} color={COLORS.stripe} position={[0, 1.55, -0.18]} radius={0.05} />
        {/* Neck rings */}
        <RBox size={[0.94, 0.8, 0.14]} color={COLORS.stripe} position={[0, 1.18, 0.98]} radius={0.06} />

        {/* Tail — held high, ringed, tip curling forward (reference pose) */}
        <group position={[0, 1.42, -1.14]} rotation={[0, tailSway, 0]}>
          <TailSeg len={0.46} thick={0.3} color={COLORS.body} curl={1.05}>
            <TailSeg len={0.44} thick={0.28} color={COLORS.stripe} curl={0.32}>
              <TailSeg len={0.42} thick={0.26} color={COLORS.body} curl={0.34}>
                <TailSeg len={0.4} thick={0.24} color={COLORS.stripe} curl={0.36}>
                  <TailSeg len={0.38} thick={0.22} color={COLORS.body} curl={0.38}>
                    <TailSeg len={0.34} thick={0.2} color={COLORS.stripe} curl={0.4} />
                  </TailSeg>
                </TailSeg>
              </TailSeg>
            </TailSeg>
          </TailSeg>
        </group>

        {/* Head */}
        <group position={[0, 1.74, 1.08]} rotation={[0, headYaw, 0]}>
          <RBox size={[0.88, 0.78, 0.8]} color={COLORS.body} position={[0, 0, 0]} radius={0.14} />
          {/* Cream cheeks / jaw */}
          <RBox size={[0.9, 0.34, 0.78]} color={COLORS.cream} position={[0, -0.26, 0.01]} radius={0.1} />
          {/* Muzzle */}
          <RBox size={[0.52, 0.34, 0.32]} color={COLORS.cream} position={[0, -0.16, 0.46]} radius={0.09} />
          {/* Pink nose */}
          <RBox size={[0.2, 0.13, 0.1]} color={COLORS.pink} position={[0, -0.04, 0.6]} radius={0.04} rough={0.45} />
          {/* Mouth line */}
          <RBox size={[0.22, 0.035, 0.04]} color={COLORS.stripe} position={[0, -0.24, 0.62]} radius={0.015} />
          {/* Forehead M stripes */}
          {[-0.24, 0, 0.24].map((x) => (
            <RBox key={x} size={[0.09, 0.26, 0.06]} color={COLORS.stripe} position={[x, 0.3, 0.39]} rotation={[-0.25, 0, 0]} radius={0.02} />
          ))}
          <Eye side={-1} />
          <Eye side={1} />
          <Ear side={-1} twitch={earTwitch} />
          <Ear side={1} twitch={0} />
          {/* Whiskers */}
          {([-1, 1] as const).map((side) =>
            [0, 1].map((i) => (
              <RBox
                key={`${side}-${i}`}
                size={[0.5, 0.025, 0.025]}
                color={COLORS.white}
                position={[side * 0.48, -0.1 - i * 0.09, 0.52]}
                rotation={[0, side * -0.45, side * (0.18 - i * 0.3)]}
                radius={0.01}
                rough={0.5}
              />
            )),
          )}
        </group>
      </group>
    </group>
  );
};
