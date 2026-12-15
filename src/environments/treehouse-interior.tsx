import React from 'react';
import * as THREE from 'three';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { RoundedBox } from '@react-three/drei';
import { Ball, Box, Cyl, V3, plankTex, textTex } from './kit';
import { ScienceFx } from '../types/schema';
import { ScienceFxMesh } from './fx';

/**
 * CLOSED treehouse interior for the the story lightning reveal
 * (structural rebuild, 2026-12-15, after five failed rounds on the
 * open-front set). Four walls, beamed ceiling, floorboards; the only
 * opening is a mullioned window in the back wall. The flash is a hard
 * directional OUTSIDE that window: the back wall is built from segments
 * around a real hole and the frame/mullions cast shadows, so the light
 * pool on the rug is window-shaped with mullion shadows raking toward
 * camera. No open-front horizon, no void, no ceiling-plane edge from
 * the reveal camera. Used ONLY by pilot scene 4.
 *
 * Room: floor y=0, back wall z=-5.5, side walls x=±7.5, ceiling y=7.4,
 * floor/ceiling/side walls run to z=+10 (behind the reveal camera).
 * Window hole: x[0.4,4.0], y[2.2,6.0] in the back wall.
 */

const WOOD_DARK = '#4A3220';
const WALL = '#6B4A2E';
const WALL_SIDE = '#5D3F27';
const FLOOR = '#7A5C3A';

let _poolGlow: THREE.CanvasTexture | null = null;
function poolGlowTex() {
  if (_poolGlow) return _poolGlow;
  const c = document.createElement('canvas');
  c.width = 256; c.height = 256;
  const ctx = c.getContext('2d')!;
  const g = ctx.createRadialGradient(128, 128, 10, 128, 128, 128);
  g.addColorStop(0, 'rgba(150,190,245,0.85)');
  g.addColorStop(0.55, 'rgba(120,165,230,0.38)');
  g.addColorStop(1, 'rgba(100,150,220,0)');
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, 256, 256);
  _poolGlow = new THREE.CanvasTexture(c);
  return _poolGlow;
}

function seeded(i: number, salt: number): number {
  const s = Math.sin(i * 127.1 + salt * 311.7) * 43758.5453;
  return s - Math.floor(s);
}

/** Small warm string-light strand (subordinate practical). */
const Strand: React.FC<{ from: V3; to: V3; sag: number; bulbs: number; seed: number }> = ({
  from, to, sag, bulbs, seed,
}) => {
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
        const rx = Math.atan2(q[2] - p[2], Math.hypot(q[0] - p[0], q[1] - p[1]));
        return <Cyl key={`w${i}`} p={mid} r={[rx, 0, rz]} rt={0.02} h={len} c="#241A12" seg={6} />;
      })}
      {pts.slice(1, -1).map((p, i) => {
        const dip = seeded(i + seed * 31, 7) > 0.85 ? Math.max(0.3, 0.7 + Math.sin(t * 17 + i * 3.1) * 0.45) : 1;
        const glow = (0.9 + Math.sin(t * 6 + i * 1.9 + seed) * 0.1) * dip;
        const col = colors[(i + seed) % colors.length];
        return (
          <group key={`b${i}`} position={[p[0], p[1] - 0.14, p[2]]}>
            <Cyl p={[0, 0.08, 0]} rt={0.03} h={0.12} c="#111827" seg={8} />
            <mesh>
              <sphereGeometry args={[0.085, 12, 10]} />
              <meshStandardMaterial color={col} emissive={col} emissiveIntensity={1.15 * glow} roughness={0.4} />
            </mesh>
          </group>
        );
      })}
    </group>
  );
};

export const TreehouseInteriorEnvironment: React.FC<{ fx?: ScienceFx[] }> = ({ fx }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const lanternFlicker = 0.92 + Math.sin((frame / fps) * 9.3) * 0.08;
  return (
    <group>
      {/* ===== LIGHTING =====
          ONE hard cold directional outside the window. It shines through
          the real hole in the back wall; frame + mullions cast the
          window-shaped pool with mullion shadows across rug/floor.
          Everything else is a subordinate warm practical. */}
      {/* Iteration 7: light swung left/high so the window pool lands
          on the floor RIGHT of the girls (centre ≈ [2.8,0,1.6]),
          coherent and visible, instead of fragmenting under them. */}
      <directionalLight
        position={[0.2, 13, -14.0]}
        intensity={7.5}
        color="#8FB8F5"
        castShadow
        shadow-mapSize-width={2048}
        shadow-mapSize-height={2048}
        shadow-camera-left={-12}
        shadow-camera-right={12}
        shadow-camera-top={12}
        shadow-camera-bottom={-12}
        shadow-camera-near={1}
        shadow-camera-far={45}
        shadow-bias={-0.0003}
        shadow-normalBias={0.03}
        shadow-radius={3}
      />
      {/* faint cool spill just inside the window (flash bounce off the
          sill/wall reveal) — edges the friend and the tee, decay keeps it local */}
      <pointLight position={[2.2, 4.6, -4.4]} intensity={2.4} distance={6} decay={2} color="#B9D4F5" />
      {/* cool bounce off the window pool on the floor, right side —
          motivated fill that edges the girls from the pool side,
          not a frontal warm wash */}
      {/* lantern practical, left wall on its crate */}
      <pointLight position={[-5.6, 2.3, -2.6]} intensity={0.25 * lanternFlicker} distance={9} decay={2} color="#FFC98A" />
      {/* faint warm practical right side (string strand) so shelf/trunk read */}
      <pointLight position={[5.6, 5.6, -3.2]} intensity={0.25} distance={10} decay={2} color="#FDBA74" />
      {/* string-light warm pool, high back-left, weak */}
      <pointLight position={[-3.5, 6.2, -3.5]} intensity={0.15} distance={13} decay={2} color="#FDBA74" />
      {/* string-light pool above-left of Lily: warm rim on her hoodie
          shoulder, headphones and letter edge (foreground silhouette
          must still read mustard, not black) */}
      <pointLight position={[-3.8, 4.8, 4.2]} intensity={1.1} distance={9} decay={2} color="#FFC98A" />
      {/* cool bounce off the window pool, low right: edges the friend's
          jacket/tee/forearm from the pool side, not frontal fill */}
      <pointLight position={[0.7, 3.1, 2.6]} intensity={3.6} distance={8} decay={2} color="#A8C8F0" />
      <pointLight position={[2.7, 1.1, 2.3]} intensity={1.1} distance={9} decay={2} color="#A8C8F0" />

      {/* ===== SHELL: floor, ceiling, beams ===== */}
      <Box p={[0, -0.16, 2.25]} s={[15.4, 0.32, 15.9]} map={plankTex(FLOOR, 7, 7)} rough={0.85} shadow />
      <Box p={[0, 7.55, 2.25]} s={[15.4, 0.3, 15.9]} map={plankTex('#4E3620', 7, 7)} rough={0.95} shadow />
      {[-4.4, -1.4, 1.6, 4.6, 7.6].map((z) => (
        <Box key={z} p={[0, 7.12, z]} s={[15.2, 0.5, 0.55]} c={WOOD_DARK} rough={0.9} shadow />
      ))}
      {/* rug under the two-shot, pulled left so the window pool's
          right half lands on floorboards and reads as light, not
          pink strips on red */}
      <Box p={[-1.9, 0.04, -0.5]} s={[5.0, 0.08, 4.2]} c="#5E2A34" rough={1} shadow />
      <Box p={[-1.9, 0.085, -0.5]} s={[4.2, 0.03, 3.5]} c="#6B3540" rough={1} />

      {/* ===== BACK WALL with a real window hole x[0.4,4.0] y[2.2,6.0] ===== */}
      {/* left segment */}
      <Box p={[-3.55, 3.7, -5.5]} s={[7.9, 7.4, 0.4]} map={plankTex(WALL, 4.5, 3)} rough={0.9} e="#46586E" ei={0.32} shadow />
      {/* right segment */}
      <Box p={[5.75, 3.7, -5.5]} s={[3.5, 7.4, 0.4]} map={plankTex(WALL, 2, 3)} rough={0.9} e="#46586E" ei={0.32} shadow />
      {/* below sill */}
      <Box p={[2.2, 1.1, -5.5]} s={[3.6, 2.2, 0.4]} map={plankTex(WALL, 2, 1.2)} rough={0.9} e="#46586E" ei={0.32} shadow />
      {/* above header */}
      <Box p={[2.2, 6.7, -5.5]} s={[3.6, 1.4, 0.4]} map={plankTex(WALL, 2, 0.8)} rough={0.9} e="#46586E" ei={0.32} shadow />
      {/* side walls + front wall behind camera (closed room) */}
      <Box p={[-7.5, 3.7, 2.25]} s={[0.4, 7.4, 15.9]} map={plankTex(WALL_SIDE, 7, 3)} rough={0.9} e="#3D4E63" ei={0.3} shadow />
      <Box p={[7.5, 3.7, 2.25]} s={[0.4, 7.4, 15.9]} map={plankTex(WALL_SIDE, 7, 3)} rough={0.9} e="#3D4E63" ei={0.3} shadow />
      <Box p={[0, 3.7, 10.1]} s={[15.4, 7.4, 0.4]} map={plankTex(WALL_SIDE, 7, 3)} rough={0.9} e="#3D4E63" ei={0.3} shadow />
      {/* corner posts + baseboards */}
      {[[-7.25, -5.25], [7.25, -5.25]].map(([x, z], i) => (
        <Box key={i} p={[x, 3.7, z]} s={[0.55, 7.4, 0.55]} c={WOOD_DARK} rough={0.9} shadow />
      ))}
      <Box p={[0, 0.28, -5.24]} s={[15, 0.56, 0.14]} c={WOOD_DARK} rough={0.9} />
      <Box p={[-7.24, 0.28, 2.25]} s={[0.14, 0.56, 15.5]} c={WOOD_DARK} rough={0.9} />
      <Box p={[7.24, 0.28, 2.25]} s={[0.14, 0.56, 15.5]} c={WOOD_DARK} rough={0.9} />

      {/* ===== WINDOW: frame, mullions (shadow casters), sill, glass ===== */}
      <group>
        {/* frame */}
        <Box p={[0.32, 4.1, -5.5]} s={[0.34, 4.15, 0.55]} c={WOOD_DARK} rough={0.85} shadow />
        <Box p={[4.08, 4.1, -5.5]} s={[0.34, 4.15, 0.55]} c={WOOD_DARK} rough={0.85} shadow />
        <Box p={[2.2, 6.08, -5.5]} s={[4.1, 0.34, 0.55]} c={WOOD_DARK} rough={0.85} shadow />
        {/* sill, proud of the wall */}
        <Box p={[2.2, 2.12, -5.32]} s={[4.3, 0.22, 0.85]} c="#5D3F27" rough={0.85} shadow />
        {/* mullions: 2 vertical, 2 horizontal — their shadows ARE the shot */}
        {[1.6, 2.8].map((x) => (
          <Box key={x} p={[x, 4.1, -5.5]} s={[0.14, 3.8, 0.4]} c={WOOD_DARK} rough={0.85} shadow />
        ))}
        {[3.42, 4.72].map((y) => (
          <Box key={y} p={[2.2, y, -5.5]} s={[3.6, 0.14, 0.4]} c={WOOD_DARK} rough={0.85} shadow />
        ))}
        {/* storm sky glass: bright flash-lit pane, rain-streaked.
            Does NOT cast shadow — the light comes through it. */}
        {[0.93, 2.2, 3.47].map((px, ci) =>
          [2.85, 4.1, 5.35].map((py, ri) => {
            const bright = ci === 1 ? (ri === 2 ? 2.6 : 2.1) : ri === 2 ? 0.75 : 0.3;
            return (
              <mesh key={`${ci}-${ri}`} position={[px, py, -5.82]}>
                <planeGeometry args={[1.32, 1.32]} />
                <meshStandardMaterial
                  color={ci === 1 ? '#B9D6F2' : '#26374E'}
                  emissive={ci === 1 ? '#DCEEFF' : '#33475F'}
                  emissiveIntensity={bright}
                  roughness={0.4}
                />
              </mesh>
            );
          })
        )}
        {/* darker storm shapes behind the glass: branch + canopy blobs */}
        <mesh position={[1.1, 5.3, -5.86]} rotation={[0, 0, 0.7]}>
          <planeGeometry args={[0.32, 2.6]} />
          <meshStandardMaterial color="#1E2C40" emissive="#1E2C40" emissiveIntensity={0.35} roughness={1} />
        </mesh>
        <mesh position={[3.6, 5.7, -5.86]}>
          <circleGeometry args={[0.95, 20]} />
          <meshStandardMaterial color="#24344A" emissive="#24344A" emissiveIntensity={0.35} roughness={1} />
        </mesh>
        {/* rain streaks running down the glass */}
        {Array.from({ length: 26 }).map((_, i) => {
          const x = 0.55 + seeded(i, 21) * 3.3;
          const y = 2.6 + seeded(i, 22) * 3.1;
          const len = 0.35 + seeded(i, 23) * 0.8;
          return (
            <Box key={i} p={[x, y, -5.78]} s={[0.035, len, 0.02]} r={[0, 0, 0.06]} c="#EAF4FF" e="#CFE6FF" ei={1.1} opacity={0.75} />
          );
        })}
      </group>

      {/* ===== DRESSING (fills frame edges, all inside the room) ===== */}
      {/* small photo strip + drawing pinned beside the poster */}
      <Box p={[-5.9, 3.2, -5.27]} s={[0.85, 1.15, 0.05]} r={[0, 0, 0.06]} c="#FDE68A" rough={0.9} />
      <Box p={[-5.9, 3.25, -5.23]} s={[0.66, 0.8, 0.03]} c="#5B7A94" e="#5B7A94" ei={0.12} rough={0.9} />
      {/* crate + lantern, left wall (was edge-cropped foreground) */}
      <Box p={[-6.3, 0.62, -3.2]} s={[1.9, 1.24, 1.9]} map={plankTex('#7C5230', 3, 2)} rough={0.95} shadow />
      <group position={[-6.3, 1.24, -3.2]}>
        <Cyl p={[0, 0.05, 0]} rt={0.34} h={0.1} c="#1F2937" seg={14} />
        <Cyl p={[0, 0.42, 0]} rt={0.27} h={0.62} c="#FDE68A" e="#F59E0B" ei={1.7 * lanternFlicker} seg={14} />
        <Cyl p={[0, 0.82, 0]} rt={0.16} rb={0.36} h={0.22} c="#1F2937" seg={14} />
      </group>
      <Box p={[-4.7, 0.16, -1.9]} s={[1.05, 0.32, 0.78]} r={[0, 0.25, 0]} c="#1D4ED8" rough={0.85} shadow />
      <Box p={[-4.65, 0.45, -1.95]} s={[0.92, 0.26, 0.68]} r={[0, -0.12, 0]} c="#DC2626" rough={0.85} shadow />
      {/* string lights: back wall left + left wall, subordinate warm */}
      {/* iteration 9: string strands removed from the waist-up reveal
          frame — they read as frontal fill and edge-cropped. */}

      {fx?.map((f) => (
        <ScienceFxMesh key={f.id} fx={f} />
      ))}
    </group>
  );
};
