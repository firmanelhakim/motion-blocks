import React, { useMemo } from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { RoundedBox } from '@react-three/drei';
import { Ball, Box, Cyl, V3, plankTex, shingleTex, textTex } from './kit';
import { ScienceFx } from '../types/schema';
import { ScienceFxMesh } from './fx';

/**
 * Treehouse in the hero's backyard at night (story pilot, 2026-12-15).
 * Platform floor is y=0 (actors stand there); the backyard ground is y=-9.
 * Front (+Z) is open with a railing and header beam so the camera looks in;
 * back/side walls, gable roof, string lights, rope ladder, the big tree
 * trunk rising through the platform, fence + house silhouettes behind.
 * Rain is built in (streaks skip the interior volume). `flash` adds a
 * lightning-flash light for the the friend reveal beat.
 */

const WOOD = '#8A5A33';
const WOOD_DARK = '#6B4226';
const WOOD_PALE = '#A97C50';
const LEAF = '#1E4634';
const LEAF_DARK = '#16352A';

function seeded(i: number, salt: number): number {
  const s = Math.sin(i * 127.1 + salt * 311.7) * 43758.5453;
  return s - Math.floor(s);
}

/** One sagging strand of string lights between two points. */
const StringLights: React.FC<{
  from: V3;
  to: V3;
  sag: number;
  bulbs: number;
  seed: number;
  dim?: number;
  bulbScale?: number;
  wireColor?: string;
}> = ({ from, to, sag, bulbs, seed, dim = 1, bulbScale = 1, wireColor = '#1F2937' }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const pts: V3[] = [];
  for (let i = 0; i <= bulbs; i++) {
    const u = i / bulbs;
    pts.push([
      from[0] + (to[0] - from[0]) * u,
      from[1] + (to[1] - from[1]) * u - Math.sin(u * Math.PI) * sag,
      from[2] + (to[2] - from[2]) * u,
    ]);
  }
  const colors = ['#FCD34D', '#FDBA74', '#FCA5A5', '#FDE68A', '#F9A8D4'];
  return (
    <group>
      {pts.slice(0, -1).map((p, i) => {
        const q = pts[i + 1];
        const mid: V3 = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2, (p[2] + q[2]) / 2];
        const len = Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]);
        const rz = Math.atan2(q[1] - p[1], q[0] - p[0]) - Math.PI / 2;
        return <Cyl key={`w${i}`} p={mid} r={[0, 0, rz]} rt={0.022} h={len} c={wireColor} seg={6} />;
      })}
      {pts.slice(1, -1).map((p, i) => {
        // Gentle deterministic flicker, a few bulbs dipping harder.
        const dip = seeded(i + seed * 31, 7) > 0.82 ? Math.max(0.25, 0.65 + Math.sin(t * 17 + i * 3.1) * 0.5) : 1;
        const glow = (0.88 + Math.sin(t * 6 + i * 1.9 + seed) * 0.12) * dip;
        const col = colors[(i + seed) % colors.length];
        return (
          <group key={`b${i}`} position={[p[0], p[1] - 0.16, p[2]]}>
            <Cyl p={[0, 0.1, 0]} rt={0.035} h={0.14} c="#111827" seg={8} />
            <mesh>
              <sphereGeometry args={[0.11 * bulbScale, 12, 10]} />
              <meshStandardMaterial color={col} emissive={col} emissiveIntensity={2.4 * glow * dim} roughness={0.4} />
            </mesh>
          </group>
        );
      })}
    </group>
  );
};

/** Wind-blown rain sheet that skips the treehouse interior volume. */
const TreehouseRain: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const streaks = useMemo(
    () =>
      Array.from({ length: 380 }).map((_, i) => ({
        x: (seeded(i, 1) - 0.5) * 56,
        z: -18 + seeded(i, 2) * 38,
        off: seeded(i, 3),
        len: 1.0 + seeded(i, 4) * 0.9,
        slant: 0.13 + seeded(i, 5) * 0.07,
      })),
    []
  );
  return (
    <group>
      {streaks.map((s, i) => {
        const p = (t / 1.6 + s.off) % 1;
        const y = 17 - p * 26.5;
        // Never rain inside the house: skip the interior box under the roof.
        if (Math.abs(s.x) < 8.2 && s.z > -7.2 && s.z < 4.7 && y < 8.2) return null;
        // Foreground sheet in front of the open front: keep it sparse and
        // off the floor so streaks don't read as rain inside the room.
        if (Math.abs(s.x) < 9 && s.z >= 4.7 && s.z < 18 && y < 9 && (y < 0.6 || seeded(i, 9) > 0.14)) return null;
        const fade = p < 0.05 ? p / 0.05 : p > 0.94 ? (1 - p) / 0.06 : 1;
        return (
          <Box
            key={i}
            p={[s.x, y, s.z]}
            s={[0.03, s.len * 0.72, 0.03]}
            r={[0, 0, s.slant]}
            c="#BFDBFE"
            e="#93C5FD"
            ei={0.4}
            rough={0.3}
            opacity={0.36 * fade}
          />
        );
      })}
    </group>
  );
};

const Tree: React.FC<{ p: V3; scale?: number; canopy?: boolean }> = ({ p, scale = 1, canopy = true }) => (
  <group position={p} scale={scale}>
    <Cyl p={[0, 7, 0]} rt={0.75} rb={1.15} h={23} c="#4A3220" seg={12} shadow />
    {canopy && (
      <>
        <Cyl p={[-1.6, 13.5, -0.4]} r={[0, 0, 0.85]} rt={0.28} rb={0.45} h={5.2} c="#4A3220" seg={10} />
        <Cyl p={[1.7, 14.6, 0.3]} r={[0.2, 0, -0.8]} rt={0.24} rb={0.4} h={4.6} c="#4A3220" seg={10} />
      </>
    )}
    {canopy && (
      <>
        <Ball p={[0, 17.5, -0.5]} rad={4.6} sc={[1.25, 0.82, 1.05]} c={LEAF} rough={0.95} />
        <Ball p={[-3.6, 15.6, 0.4]} rad={3.1} sc={[1.15, 0.8, 1]} c={LEAF_DARK} rough={0.95} />
        <Ball p={[3.8, 16.2, -0.2]} rad={3.4} sc={[1.15, 0.85, 1]} c={LEAF} rough={0.95} />
        <Ball p={[0.6, 19.6, -1.2]} rad={3.2} sc={[1.1, 0.75, 1]} c={LEAF_DARK} rough={0.95} />
      </>
    )}
  </group>
);

export const TreehouseEnvironment: React.FC<{ night?: boolean; flash?: boolean; minimal?: boolean; fx?: ScienceFx[] }> = ({
  flash = false,
  minimal = false,
  fx,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const lanternFlicker = 0.92 + Math.sin(frame / fps * 9.3) * 0.08;
  // Lightning beat: interior wood goes cold/desaturated so the reveal
  // reads as a blue-white flash freezing the room, not warm room light.
  const wallBack = flash ? '#4E4238' : '#6E4A2A';
  const wallSide = flash ? '#2A2018' : '#654326';
  const floorWood = flash ? '#17110D' : '#5F4023';
  const railWood = flash ? '#3E342C' : WOOD;
  const railPale = flash ? '#453C34' : WOOD_PALE;
  const rugOuter = flash ? '#33222B' : '#571414';
  const rugInner = flash ? '#3E2833' : '#6B1A1A';
  return (
    <group>
      {/* Warm interior light from string lights + lantern (nearly killed
          on the flash beat so the cold light owns the frame) */}
      <pointLight position={[0, 5.9, 1.2]} intensity={flash ? 2.2 : 3.6} distance={15} decay={2} color="#FDBA74" />
      <pointLight position={[-5.2, 2.1, -4.2]} intensity={(flash ? 0.7 : 2.6) * lanternFlicker} distance={10} decay={2} color="#F59E0B" />
      {/* Cool storm fill through the open front — moonless sky bounce.
          Keeps faces and the letter readable against the dark room. */}
      <pointLight position={[0, 4.6, 13]} intensity={flash ? 0.15 : 8} distance={42} decay={2} color="#7FA8E8" />
      {/* Yard lift: faint cool storm bounce over the wet ground so the
          wide shot's lower half reads as yard, not void. */}
      <pointLight position={[0, -0.5, 27]} intensity={flash ? 0.4 : 40} distance={85} decay={2} color="#6E93C8" />
      {/* Lightning flash light (reveal beat, restaged inside the room) */}
      {flash && (
        <>
          {/* ONE hard strike through the back-wall window, behind the friend:
              the directional sits just inside the window so the wall
              doesn't shadow the room; rays rake forward-right, rimming
              the friend's braids and the hero's hoodie and throwing long shadows
              toward camera. No frontal fill — the friend's face is carried by
              her candlelight, corners fall to near-black. */}
          <directionalLight
            position={[15, 9.5, 19]}
            intensity={7}
            color="#CFE4FF"
            castShadow
            shadow-mapSize-width={2048}
            shadow-mapSize-height={2048}
            shadow-camera-left={-13}
            shadow-camera-right={13}
            shadow-camera-top={13}
            shadow-camera-bottom={-13}
            shadow-camera-near={0.5}
            shadow-camera-far={45}
            shadow-bias={-0.0004}
          />
          {/* Faint low bounce off the floor in front of the girls so
              the hero's back/hoodie and the friend's tee read without flattening
              the flash. Weak and low — never a frontal wash. */}
          <pointLight position={[-5.6, 3.6, -0.6]} intensity={3.2} distance={13} decay={2} color="#F5B26B" />
          <pointLight position={[-1.2, 1.1, -2.6]} intensity={1.6} distance={15} decay={2} color="#6E8CBE" />
        </>
      )}

      {/* ---- Backyard ground, fence, house silhouettes ---- */}
      <Box p={[0, -9.35, -14]} s={[240, 0.7, 150]} c={flash ? "#0D1C12" : "#142A1C"} rough={0.9} />
      {/* wet front yard: lower roughness so storm/window light sheens */}
      <Box p={[0, -8.98, 12]} s={[130, 0.08, 62]} c={flash ? "#12241A" : "#1E3A28"} rough={flash ? 0.85 : 0.5} />
{!minimal && (<>
      {/* puddles catching sky + window light */}
      {[
        [-8.5, 13.5, 3.4, 1.5], [3.5, 16.5, 4.2, 1.8], [10.5, 11, 2.8, 1.3],
        [-14, 7.5, 3.0, 1.4], [6.5, 6.8, 2.4, 1.1], [-3, 20.5, 4.6, 1.9],
        [15, 17, 3.6, 1.6], [-11, 18, 3.2, 1.4],
      ].map(([x, z, rx, rz], i) => (
        <mesh key={`pud${i}`} position={[x, -8.9, z]} scale={[rx * 0.78, 1, rz * 0.78]} receiveShadow>
          <cylinderGeometry args={[1, 1, 0.05, 26]} />
          <meshStandardMaterial color="#213E55" emissive="#16283C" emissiveIntensity={0.35} roughness={0.12} metalness={0.3} transparent opacity={0.88} />
        </mesh>
      ))}
      {/* stepping stones */}
      {[-6, -3, 0, 3].map((x, i) => (
        <Cyl key={i} p={[x * 0.7, -8.9, 6.5 + i * 2.2]} rt={0.85} h={0.14} c="#5B6B7F" seg={14} />
      ))}
      {/* fence */}
</>)}

      {Array.from({ length: 21 }).map((_, i) => (
        <Box key={i} p={[-34 + i * 3.4, -6.9, -15.5]} s={[0.32, 4.4, 0.18]} c="#5A4128" rough={0.9} />
      ))}
      <Box p={[0, -5.9, -15.4]} s={[70, 0.3, 0.14]} c="#5B422A" rough={0.95} />
      <Box p={[0, -7.6, -15.4]} s={[70, 0.3, 0.14]} c="#5B422A" rough={0.95} />
      {/* the hero's house, back-left, lit windows */}
      <group position={[-20, -9, -13]}>
        <Box p={[0, 4.6, 0]} s={[13, 9.2, 8]} c="#334155" rough={0.9} shadow />
        <Box p={[0, 10.1, 0]} s={[14.2, 0.5, 9.4]} c="#1E293B" rough={0.9} />
        <Box p={[-3.4, 6.2, 4.02]} s={[2.5, 2.9, 0.1]} c="#1E293B" rough={0.9} /><Box p={[-3.4, 6.2, 4.08]} s={[2.2, 2.6, 0.12]} c="#FDE68A" e="#F59E0B" ei={0.55} /><Box p={[-3.4, 6.2, 4.16]} s={[0.14, 2.6, 0.05]} c="#1E293B" /><Box p={[-3.4, 6.2, 4.16]} s={[2.2, 0.14, 0.05]} c="#1E293B" />
        <Box p={[2.8, 6.2, 4.02]} s={[2.5, 2.9, 0.1]} c="#1E293B" rough={0.9} /><Box p={[2.8, 6.2, 4.08]} s={[2.2, 2.6, 0.12]} c="#FDE68A" e="#F59E0B" ei={0.45} /><Box p={[2.8, 6.2, 4.16]} s={[0.14, 2.6, 0.05]} c="#1E293B" /><Box p={[2.8, 6.2, 4.16]} s={[2.2, 0.14, 0.05]} c="#1E293B" />
        <Box p={[0.2, 2.2, 4.05]} s={[1.9, 4.4, 0.14]} c="#1E293B" rough={0.9} />
        <Box p={[1.9, 2.6, 4.05]} s={[1.7, 1.9, 0.12]} c="#FEF3C7" e="#F59E0B" ei={0.8} />
      </group>
{!minimal && (<>
      {/* neighbour house, back-right, further and darker */}
      <group position={[24, -9, -19]}>
        <Box p={[0, 4, 0]} s={[11, 8, 7]} c="#273549" rough={0.95} />
        <Box p={[0, 8.7, 0]} s={[12, 0.5, 8.2]} c="#16202E" rough={0.95} />
        <Box p={[-2.6, 5.4, 3.55]} s={[1.9, 2.2, 0.12]} c="#FDE68A" e="#F59E0B" ei={0.5} />
        <Box p={[2.6, 5.4, 3.55]} s={[1.9, 2.2, 0.12]} c="#0F172A" rough={0.9} />
      </group>
</>)}
      {/* distant tree line so the horizon never shows a set edge */}
      {[-46, -36, -27, -18, -8, 3, 13, 23, 33, 44].map((x, i) => (
        <group key={i} position={[x, -9, -30 - (i % 3) * 4]}>
          <Cyl p={[0, 5, 0]} rt={0.5} rb={0.8} h={11} c="#2A1D12" seg={8} />
          <Ball p={[0, 12.5, 0]} rad={4.6 + (i % 3)} sc={[1.25, 0.85, 1]} c="#12291E" rough={1} />
        </group>
      ))}
{!minimal && (<>
      {/* bushes */}
      {[[-13, -11], [-9.5, -12.5], [11, -12], [15.5, -10.5], [-16, -4], [17, -3]].map(([x, z], i) => (
        <Ball key={i} p={[x, -8.2, z]} rad={1.7} sc={[1.35, 0.62, 1]} c={i % 2 ? LEAF : LEAF_DARK} rough={1} />
      ))}

      {/* hedge row closing the right horizon */}
      {[19, 26, 33].map((x, i) => (
        <Ball key={`hedge${i}`} p={[x, -7.6, -13 - i * 2]} rad={2.6} sc={[1.5, 0.75, 1]} c="#16301F" rough={1} />
      ))}
</>)}
      {/* ---- Trees ---- */}
      <Tree p={[4.9, -9, -4.9]} canopy={false} />
      {/* main canopy sits ABOVE the roof, never inside the room */}
      <Ball p={[5.2, 13.6, -5.6]} rad={4.4} sc={[1.3, 0.72, 1.05]} c={LEAF} rough={0.95} />
      <Ball p={[1.2, 14.8, -6.4]} rad={3.4} sc={[1.2, 0.7, 1]} c={LEAF_DARK} rough={0.95} />
      <Ball p={[9.4, 14.2, -5.2]} rad={3.2} sc={[1.15, 0.72, 1]} c={LEAF} rough={0.95} />
      <Tree p={[-15.5, -9, -3.5]} scale={0.92} />
      <Tree p={[16.5, -9, -9]} scale={1.05} />
{!minimal && (<>
      {/* tire swing on the left tree */}
      <Cyl p={[-14.2, 2.6, -0.6]} r={[0.15, 0, 1.15]} rt={0.2} rb={0.34} h={4.6} c="#4A3220" seg={10} />
      <Cyl p={[-13.2, -1.4, -0.2]} rt={0.045} h={7.4} c="#9A7B4F" seg={8} />
      <mesh position={[-13.2, -5.4, -0.2]} rotation={[Math.PI / 2.25, 0, 0]} castShadow>
        <torusGeometry args={[0.85, 0.3, 12, 24]} />
        <meshStandardMaterial color="#1F2937" roughness={0.9} />
      </mesh>

</>)}
      {/* ---- Platform + supports ---- */}
      <Box p={[0, -0.32, -1]} s={[16, 0.64, 12.4]} map={plankTex(floorWood, 6, 4)} rough={0.9} shadow />
      <Box p={[0, -0.78, -1]} s={[15, 0.3, 11.4]} c={WOOD_DARK} rough={0.95} />
      {[[-6.9, 4.3], [6.9, 4.3], [-6.9, -6.1], [6.9, -6.1]].map(([x, z], i) => (
        <Box key={i} p={[x, -4.9, z]} s={[0.6, 8.4, 0.6]} c={WOOD_DARK} rough={0.95} shadow />
      ))}
      <Box p={[-4.4, -4.9, 4.3]} s={[0.4, 9.6, 0.4]} r={[0, 0, 0.55]} c={WOOD_DARK} rough={0.95} />
      <Box p={[4.4, -4.9, 4.3]} s={[0.4, 9.6, 0.4]} r={[0, 0, -0.55]} c={WOOD_DARK} rough={0.95} />

      {/* ---- Walls (back + sides; front open) ---- */}
      <Box p={[0, 3.6, -6.7]} s={[14.4, 7.2, 0.38]} map={plankTex(wallBack, 5, 2.4)} rough={0.9} shadow />
      <Box p={[-7.05, 3.6, -2.55]} s={[0.38, 7.2, 8.6]} map={plankTex(wallSide, 3.4, 2.4)} rough={0.9} shadow />
      <Box p={[7.05, 3.6, -2.55]} s={[0.38, 7.2, 8.6]} map={plankTex(wallSide, 3.4, 2.4)} rough={0.9} shadow />
      {/* Flash-beat only: extend side walls to the front posts so the
          reveal frame shows no side openings / wall ends (dollhouse edge). */}
      {flash && (
        <>
          <Box p={[-7.05, 3.6, 3.15]} s={[0.38, 7.2, 2.9]} map={plankTex(wallSide, 1.2, 2.4)} rough={0.9} shadow />
          <Box p={[7.05, 3.6, 3.15]} s={[0.38, 7.2, 2.9]} map={plankTex(wallSide, 1.2, 2.4)} rough={0.9} shadow />
        </>
      )}
      {/* corner / front posts + header beam */}
      {[[-7.05, 4.55], [7.05, 4.55]].map(([x, z], i) => (
        <Box key={i} p={[x, 3.6, z]} s={[0.52, 7.2, 0.52]} c={WOOD_DARK} rough={0.9} shadow />
      ))}
      <Box p={[0, 7.05, 4.55]} s={[14.9, 0.55, 0.55]} c={WOOD_DARK} rough={0.9} shadow />
      <Box p={[-7.05, 7.05, -1]} s={[0.5, 0.5, 11.6]} c={WOOD_DARK} rough={0.9} />
      <Box p={[7.05, 7.05, -1]} s={[0.5, 0.5, 11.6]} c={WOOD_DARK} rough={0.9} />

      {/* ---- Gable roof ---- */}
      <Box p={[0, 8.95, 2.35]} s={[16.8, 0.3, 7.6]} r={[0.375, 0, 0]} map={shingleTex(flash ? '#33261F' : '#5B3A29', 12, 5)} rough={0.95} shadow />
      <Box p={[0, 8.95, -4.35]} s={[16.8, 0.3, 7.6]} r={[-0.375, 0, 0]} map={shingleTex(flash ? '#2E221C' : '#53352A', 12, 5)} rough={0.95} shadow />
      {/* Flash-beat only: close the room overhead so the reveal frame
          shows a ceiling and full-height walls, never black void, a
          ceiling-plane edge, or wall tops ending against blackness. */}
      {flash && (
        <>
          <Box p={[0, 8.5, 2.2]} s={[14.6, 0.18, 7.6]} r={[0.375, 0, 0]} map={plankTex('#4A3B30', 6, 3)} e="#36465E" ei={0.5} rough={0.95} shadow />
          <Box p={[0, 8.5, -4.2]} s={[14.6, 0.18, 7.6]} r={[-0.375, 0, 0]} map={plankTex('#44362C', 6, 3)} e="#36465E" ei={0.5} rough={0.95} shadow />
          <Box p={[0, 8.7, -6.7]} s={[14.4, 3.0, 0.38]} map={plankTex(wallBack, 5, 1.2)} e="#2E3C50" ei={0.42} rough={0.9} shadow />
          <Box p={[-7.05, 8.7, -1]} s={[0.38, 3.0, 11.6]} map={plankTex(wallSide, 4, 1.2)} e="#2E3C50" ei={0.42} rough={0.9} shadow />
          <Box p={[7.05, 8.7, -1]} s={[0.38, 3.0, 11.6]} map={plankTex(wallSide, 4, 1.2)} e="#2E3C50" ei={0.42} rough={0.9} shadow />
          <Box p={[0, 7.3, 4.55]} s={[14.9, 2.2, 0.5]} c={WOOD_DARK} rough={0.9} shadow />
        </>
      )}
      <Cyl p={[0, 10.28, -1]} r={[0, 0, Math.PI / 2]} rt={0.24} h={16.9} c={WOOD_DARK} seg={10} />

      {[-7.05, 7.05].map((x) => (
        <group key={x}>
          <Box p={[x, 7.75, -1]} s={[0.38, 1.1, 9.6]} map={plankTex(wallSide, 3.4, 1)} rough={0.9} />
          <Box p={[x, 8.7, -1]} s={[0.38, 0.95, 6.4]} map={plankTex(wallSide, 2.4, 1)} rough={0.9} />
          <Box p={[x, 9.55, -1]} s={[0.38, 0.85, 3.2]} map={plankTex(wallSide, 1.4, 1)} rough={0.9} />
        </group>
      ))}

      {/* ---- Front railing (gap centre-right for the ladder) ---- */}
      {[
        [-4.55, 4.9],
        [5.6, 2.9],
      ].map(([cx, w], i) => (
        <group key={i}>
          <Box p={[cx, 1.62, 4.55]} s={[w, 0.24, 0.3]} c={railWood} rough={0.9} shadow />
          <Box p={[cx, 0.55, 4.55]} s={[w, 0.18, 0.22]} c={railWood} rough={0.9} />
          {Array.from({ length: Math.floor(w / 0.85) }).map((_, j) => (
            <Box
              key={j}
              p={[cx - w / 2 + 0.45 + j * 0.85, 0.82, 4.55]}
              s={[0.16, 1.6, 0.16]}
              c={railPale}
              rough={0.9}
            />
          ))}
        </group>
      ))}
{!minimal && (<>
      {/* folded throw on the teal cushion */}
      <RoundedBox position={[-5.6, 1.02, -1.6]} args={[1.7, 0.34, 1.7]} radius={0.14} rotation={[0, 0.18, 0]} castShadow receiveShadow>
        <meshStandardMaterial color={flash ? '#3A3E55' : '#5B5EA6'} roughness={1} />
      </RoundedBox>

</>)}
      {/* ---- Rope ladder ---- */}
      <group position={[2.9, 0, 5.05]}>
        <Cyl p={[-0.55, -4.75, 0]} rt={0.05} h={8.7} c="#B08954" seg={8} />
        <Cyl p={[0.55, -4.75, 0]} rt={0.05} h={8.7} c="#B08954" seg={8} />
        {Array.from({ length: 10 }).map((_, i) => (
          <Cyl key={i} p={[0, -0.7 - i * 0.92, 0]} r={[0, 0, Math.PI / 2]} rt={0.07} h={1.3} c={WOOD_PALE} seg={8} />
        ))}
      </group>

      {/* ---- Back-wall window (moon glow) + posters ---- */}
      <group position={[-3.9, 4.35, -6.44]}>
        <Box p={[0, 0, 0]} s={[2.9, 2.9, 0.14]} c={WOOD_DARK} rough={0.9} />
        <Box p={[0, 0, 0.09]} s={[2.45, 2.45, 0.06]} c={flash ? "#BFD8F5" : "#16283C"} e={flash ? "#CFE4FF" : "#2A4A6E"} ei={flash ? 2.6 : 0.18} rough={0.35} />
        {[-0.85, -0.45, -0.05, 0.4, 0.8].map((wx, wi) => (
          <Box key={wi} p={[wx, 0.25 - (wi % 3) * 0.35, 0.14]} s={[0.045, 1.5, 0.03]} r={[0, 0, 0.1]} c="#9FC2E8" e="#7FA8C9" ei={flash ? 0.9 : 0.5} opacity={0.55} />
        ))}
        <Box p={[0, 0, 0.13]} s={[0.14, 2.45, 0.05]} c={WOOD_DARK} />
        <Box p={[0, 0, 0.13]} s={[2.45, 0.14, 0.05]} c={WOOD_DARK} />
      </group>
{!minimal && (<>
      <mesh position={[6.82, 4.6, -1.4]} rotation={[0, -Math.PI / 2, -0.03]}>
        <planeGeometry args={[3.1, 2.0]} />
        <meshStandardMaterial
          map={textTex(
            [
              { text: 'WILLOW CREEK', size: 92, color: '#FDE68A' },
              { text: 'FOUNDERS’ DAY', size: 72, color: '#FCA5A5' },
            ],
            { w: 1024, h: 660, bg: '#1E3A5F', border: '#FDE68A', borderWidth: 18 }
          )}
          roughness={0.9}
        />
      </mesh>

</>)}
{!minimal && (<>
      {/* ---- Interior dressing ---- */}
      <Cyl p={[-0.6, 0.04, -0.6]} rt={3.3} h={0.09} c={rugOuter} seg={28} />
      <Cyl p={[-0.6, 0.09, -0.6]} rt={2.5} h={0.05} c={rugInner} seg={28} />
      {/* cushions */}
      <RoundedBox position={[-5.6, 0.42, -1.6]} args={[1.9, 0.85, 1.9]} radius={0.28} castShadow receiveShadow>
        <meshStandardMaterial color={flash ? '#2A4A4A' : '#0F766E'} roughness={1} />
      </RoundedBox>
      <RoundedBox position={[-5.9, 0.42, 0.9]} args={[1.8, 0.85, 1.8]} radius={0.28} rotation={[0, 0.4, 0]} castShadow receiveShadow>
        <meshStandardMaterial color={flash ? '#5A4632' : '#B45309'} roughness={1} />
      </RoundedBox>
      <RoundedBox position={[5.9, 0.42, 1.6]} args={[1.85, 0.85, 1.85]} radius={0.28} rotation={[0, -0.3, 0]} castShadow receiveShadow>
        <meshStandardMaterial color={flash ? '#54404C' : '#9D5C74'} roughness={1} />
      </RoundedBox>
      {/* crate table + lantern + books + mug */}
      <Box p={[-5.2, 0.62, -4.4]} s={[1.9, 1.24, 1.9]} map={plankTex('#7C5230', 3, 2)} rough={0.95} shadow />
      <group position={[-5.2, 1.24, -4.4]}>
        <Cyl p={[0, 0.05, 0]} rt={0.34} h={0.1} c="#1F2937" seg={14} />
        <Cyl p={[0, 0.42, 0]} rt={0.27} h={0.62} c="#FDE68A" e="#F59E0B" ei={(flash ? 0.45 : 1.5) * lanternFlicker} seg={14} />
        <Cyl p={[0, 0.82, 0]} rt={0.16} rb={0.36} h={0.22} c="#1F2937" seg={14} />
      </group>
      <Box p={[-4.15, 0.16, -4.9]} s={[1.05, 0.32, 0.78]} r={[0, 0.25, 0]} c="#1D4ED8" rough={0.85} />
      <Box p={[-4.1, 0.45, -4.85]} s={[0.92, 0.26, 0.68]} r={[0, -0.12, 0]} c="#DC2626" rough={0.85} />
      {/* skateboard leaning on the right wall (the friend's, rainbow deck) */}
      {!flash && (<group position={[6.72, 1.12, -3.4]} rotation={[-0.16, -Math.PI / 2, 0.1]}>
        <RoundedBox args={[0.85, 2.9, 0.12]} radius={0.3} castShadow>
          <meshStandardMaterial color="#F97316" roughness={0.6} />
        </RoundedBox>
        <Box p={[0, 0.7, 0.09]} s={[0.86, 0.5, 0.04]} c="#FACC15" />
        <Box p={[0, 0, 0.09]} s={[0.86, 0.5, 0.04]} c="#22C55E" />
        <Box p={[0, -0.7, 0.09]} s={[0.86, 0.5, 0.04]} c="#3B82F6" />
      </group>)}

</>)}
      {/* ---- String lights ---- */}
      {/* Foreground strands: on the flash beat the bulbs shrink and go
          near-dark so they never compete with the lightning. */}
      <StringLights dim={flash ? 0.4 : 1} bulbScale={flash ? 0.8 : 1} from={[-7, 6.85, 4.85]} to={[0, 6.9, 5.0]} sag={0.85} bulbs={9} seed={1} />
      <StringLights dim={flash ? 0.4 : 1} bulbScale={flash ? 0.8 : 1} from={[0, 6.9, 5.0]} to={[7, 6.85, 4.85]} sag={0.85} bulbs={9} seed={2} />
      <StringLights dim={flash ? 0.55 : 1} bulbScale={flash ? 0.8 : 1} wireColor={flash ? '#46536A' : undefined} from={[-6.7, 6.5, -6.25]} to={[0, 6.55, -6.25]} sag={0.8} bulbs={8} seed={3} />
      <StringLights dim={flash ? 0.55 : 1} bulbScale={flash ? 0.8 : 1} wireColor={flash ? '#46536A' : undefined} from={[0, 6.55, -6.25]} to={[6.7, 6.5, -6.25]} sag={0.8} bulbs={8} seed={4} />
      <StringLights dim={flash ? 0.12 : 1} bulbScale={flash ? 0.65 : 1} wireColor={flash ? '#46536A' : undefined} from={[-6.8, 6.4, 4.4]} to={[-6.8, 6.45, -5.8]} sag={0.7} bulbs={9} seed={5} />

      {flash && (
        <group>
        </group>
      )}
      <TreehouseRain />
      {fx?.map((f) => (
        <ScienceFxMesh key={f.id} fx={f} />
      ))}
    </group>
  );
};
