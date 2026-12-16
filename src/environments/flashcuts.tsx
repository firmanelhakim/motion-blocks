import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { Box, Cyl, Ball } from './kit';
import { ScienceFx } from '../types/schema';
import { ScienceFxMesh } from './fx';

/** Minimal clean flash-cut sets for IN THIS TOWN Scene 1 (0.3s beats).
 * One subject, generous negative space, nothing else. */

export const ArchiveEnvironment: React.FC<{ fx?: ScienceFx[] }> = ({ fx }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sweep = Math.sin((frame / fps) * 2.2) * 0.5;
  const cabinets = [-9, -6, -3, 0, 3, 6, 9];
  return (
    <group>
      <Box p={[0, -0.3, -2]} s={[44, 0.6, 30]} c="#11151C" rough={0.95} />
      <Box p={[0, 7, -13]} s={[44, 15, 0.6]} c="#0C1017" rough={0.95} />
      {cabinets.map((x) => (
        <group key={x} position={[x * 1.35, 0, -9]}>
          <Box p={[0, 4.4, 0]} s={[3.4, 8.8, 1.6]} c="#3A465C" rough={0.6} metal={0.35} shadow />
          {[1.4, 3.4, 5.4, 7.4].map((y) => (
            <group key={y}>
              <Box p={[0, y, 0.83]} s={[2.9, 1.7, 0.06]} c="#4A5872" rough={0.55} metal={0.35} />
              <Box p={[0, y + 0.35, 0.88]} s={[0.9, 0.32, 0.05]} c="#CBD5E1" e="#94A3B8" ei={0.25} />
              <Box p={[0, y - 0.35, 0.9]} s={[1.1, 0.12, 0.08]} c="#141A24" />
            </group>
          ))}
        </group>
      ))}
      {/* flashlight beam sweeping from lower-left */}
      <group position={[-6.1, 2.7, 6]} rotation={[0.12, sweep, 0]}>
        <mesh position={[0, 0.9, -7]} rotation={[Math.PI / 2 + 0.1, 0, 0]}>
          <coneGeometry args={[3.1, 15, 24, 1, true]} />
          <meshBasicMaterial color="#DCE9F5" transparent opacity={0.035} depthWrite={false} side={2} />
        </mesh>
        {/* torch body + lens + hand gripping it + forearm out of frame */}
        <mesh position={[0, 0.05, 0.55]} rotation={[Math.PI / 2, 0, 0]} castShadow>
          <cylinderGeometry args={[0.2, 0.24, 1.15, 14]} />
          <meshStandardMaterial color="#1F2430" roughness={0.4} metalness={0.5} />
        </mesh>
        <mesh position={[0, 0.05, -0.05]} rotation={[Math.PI / 2, 0, 0]}>
          <cylinderGeometry args={[0.3, 0.24, 0.22, 14]} />
          <meshStandardMaterial color="#FFF3C4" emissive="#FDE68A" emissiveIntensity={2.2} roughness={0.3} />
        </mesh>
        <mesh position={[0, -0.18, 0.62]} castShadow>
          <boxGeometry args={[0.52, 0.42, 0.62]} />
          <meshStandardMaterial color="#E8B48C" roughness={0.55} />
        </mesh>
        <mesh position={[-0.55, -1.15, 0.95]} rotation={[0.35, 0, 0.45]} castShadow>
          <cylinderGeometry args={[0.34, 0.42, 2.6, 12]} />
          <meshStandardMaterial color="#E8A812" roughness={0.7} />
        </mesh>
      </group>
      <pointLight position={[-6.1, 2.9, 6]} intensity={60} distance={34} decay={2} color="#FFE9B8" />
      {fx?.map((f) => <ScienceFxMesh key={f.id} fx={f} />)}
    </group>
  );
};

export const StageEnvironment: React.FC<{ fx?: ScienceFx[] }> = ({ fx }) => (
  <group>
    <Box p={[0, -0.3, 0]} s={[44, 0.6, 30]} c="#171019" rough={0.9} />
    {/* curtain backdrop: simple vertical folds */}
    {Array.from({ length: 13 }).map((_, i) => (
      <Box key={i} p={[-18 + i * 3, 7.5, -10]} s={[2.7, 15, 0.7]} c={i % 2 ? '#4A1220' : '#5E1628'} rough={1} />
    ))}
    {/* mic stand centre */}
    <Cyl p={[0, 0.12, 0]} rt={1.15} h={0.24} c="#0B0B10" seg={24} />
    <Cyl p={[0, 2.5, 0]} rt={0.09} h={4.8} c="#1F2430" seg={10} metal={0.6} rough={0.35} />
    <group position={[0.35, 5.05, 0]} rotation={[0, 0, -0.5]}>
      <Cyl p={[0, 0, 0]} rt={0.17} h={1.15} c="#14161D" seg={12} />
      <Ball p={[0, 0.72, 0]} rad={0.42} c="#2A2F3D" rough={0.5} />
      <Ball p={[0, 0.72, 0]} rad={0.43} sc={[1, 0.55, 1]} c="#454E66" rough={0.45} />
    </group>
    {/* single spotlight cone */}
    <mesh position={[0, 7.2, 1.2]} rotation={[0.1, 0, 0]}>
      <coneGeometry args={[3.4, 13, 28, 1, true]} />
      <meshBasicMaterial color="#FFF3D6" transparent opacity={0.035} depthWrite={false} side={2} />
    </mesh>
    <pointLight position={[0, 8.5, 4]} intensity={55} distance={34} decay={2} color="#FFE9BC" />
    {fx?.map((f) => <ScienceFxMesh key={f.id} fx={f} />)}
  </group>
);

export const PartyEnvironment: React.FC<{ fx?: ScienceFx[] }> = ({ fx }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const ledCols = ['#F472B6', '#38BDF8', '#FACC15', '#A78BFA', '#34D399'];
  return (
    <group>
      <Box p={[0, -0.3, 0]} s={[48, 0.6, 32]} c="#101623" rough={0.95} />
      <Box p={[0, 7, -13]} s={[48, 15, 0.6]} c="#0B1120" rough={0.95} />
      {/* one clean LED string across the back */}
      {Array.from({ length: 17 }).map((_, i) => {
        const x = -16 + i * 2;
        const y = 9.2 - Math.cos((i / 16) * Math.PI * 2) * 0.55;
        const col = ledCols[i % ledCols.length];
        const on = 0.75 + Math.sin(t * 6 + i * 1.3) * 0.25;
        return <Ball key={i} p={[x, y, -9]} rad={0.24} c={col} e={col} ei={2.2 * on} />;
      })}
      {/* phones filming at the edges, each HELD: palm behind the phone,
          fingers wrapping the inner edge, forearm running down-out of
          frame toward the unseen holder. Nothing floats. */}
      {[[-6.6, 2.9, 1.2, 0.35], [6.8, 3.2, 1.0, -0.35]].map(([x, y, z, ry], i) => {
        const sd = x < 0 ? -1 : 1;
        const skin = i === 0 ? '#E8B48C' : '#C68863';
        const sleeve = i === 0 ? '#334155' : '#7C2D12';
        return (
          <group key={i} position={[x, y, z]} rotation={[0, ry, 0]}>
            <Box p={[0, 0, 0]} s={[0.85, 1.65, 0.14]} c="#0A0A0F" rough={0.4} />
            <Box p={[0, 0, 0.09]} s={[0.7, 1.45, 0.04]} c="#AFC9E4" e="#8FB4D9" ei={0.65} />
            <Ball p={[0.24, 0.6, 0.13]} rad={0.07} c="#EF4444" e="#EF4444" ei={2.5} />
            {/* palm flat against the phone back */}
            <Box p={[sd * 0.08, -0.35, -0.16]} s={[0.72, 1.0, 0.2]} c={skin} rough={0.55} />
            {/* fingers wrapping the inner edge onto the front */}
            {[-0.05, -0.35, -0.65].map((fy, fi) => (
              <mesh key={fi} position={[-sd * 0.42, fy, 0.03]} rotation={[0, 0, Math.PI / 2 - sd * 0.15]} castShadow>
                <capsuleGeometry args={[0.085, 0.22, 4, 10]} />
                <meshStandardMaterial color={skin} roughness={0.55} />
              </mesh>
            ))}
            {/* thumb up the outer front edge */}
            <mesh position={[sd * 0.42, -0.25, 0.05]} rotation={[0, 0, sd * 0.2]} castShadow>
              <capsuleGeometry args={[0.085, 0.4, 4, 10]} />
              <meshStandardMaterial color={skin} roughness={0.55} />
            </mesh>
            {/* wrist + forearm sleeve down and out of frame */}
            <mesh position={[sd * 0.55, -1.35, -0.3]} rotation={[0.15, 0, sd * 0.5]} castShadow>
              <cylinderGeometry args={[0.34, 0.42, 2.6, 12]} />
              <meshStandardMaterial color={sleeve} roughness={0.7} />
            </mesh>
            <mesh position={[sd * 0.18, -0.85, -0.2]} rotation={[0.1, 0, sd * 0.35]} castShadow>
              <cylinderGeometry args={[0.26, 0.3, 0.7, 12]} />
              <meshStandardMaterial color={skin} roughness={0.55} />
            </mesh>
          </group>
        );
      })}
      <pointLight position={[0, 7, 7]} intensity={30} distance={36} decay={2} color="#BFD4FF" />
      {fx?.map((f) => <ScienceFxMesh key={f.id} fx={f} />)}
    </group>
  );
};

/** Cafeteria: long tables, benches, serving counter, banner wall. */
export const CafeteriaEnvironment: React.FC<{ fx?: ScienceFx[] }> = ({ fx }) => (
  <group>
    <Box p={[0, -0.3, 0]} s={[48, 0.6, 34]} c="#8FA3B8" rough={0.9} />
    <Box p={[0, 7, -13]} s={[48, 15, 0.6]} c="#A9BFD4" rough={0.95} />
    <Box p={[0, 10.6, -12.6]} s={[20, 2.2, 0.2]} c="#F59E0B" e="#F59E0B" ei={0.25} />
    {[-9, 0, 9].map((x) => (
      <group key={x} position={[x, 0, -3]}>
        <Box p={[0, 2.2, 0]} s={[7, 0.3, 2.6]} c="#D7E3EE" rough={0.5} shadow />
        <Box p={[0, 1.0, 0]} s={[6.4, 2.0, 0.5]} c="#94A3B8" rough={0.6} />
        <Box p={[0, 1.15, 2.1]} s={[7, 0.25, 1.0]} c="#64748B" rough={0.6} shadow />
        <Box p={[0, 1.15, -2.1]} s={[7, 0.25, 1.0]} c="#64748B" rough={0.6} shadow />
        {[-2.2, 0.4, 2.4].map((tx, i) => (
          <Cyl key={i} p={[tx, 2.45, (i % 2 ? 0.6 : -0.6)]} rt={0.55} h={0.12} c="#F1F5F9" seg={18} />
        ))}
      </group>
    ))}
    <pointLight position={[0, 11, 6]} intensity={34} distance={44} decay={2} color="#FFF3D6" />
    {fx?.map((f) => <ScienceFxMesh key={f.id} fx={f} />)}
  </group>
);

/** Alley behind the old post office: brick walls, neon sign, bins, puddles. */
export const AlleyEnvironment: React.FC<{ fx?: ScienceFx[] }> = ({ fx }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const buzz = 0.75 + (Math.sin((frame / fps) * 47) > 0.72 ? -0.45 : 0.25);
  return (
    <group>
      <Box p={[0, -0.3, 0]} s={[40, 0.6, 34]} c="#1C2129" rough={0.95} />
      <Box p={[0, 8, -9]} s={[40, 17, 0.8]} c="#4A2E2A" rough={1} />
      <Box p={[-13, 8, 0]} s={[0.8, 17, 26]} c="#3E2723" rough={1} />
      <Box p={[13, 8, 0]} s={[0.8, 17, 26]} c="#3E2723" rough={1} />
      {/* neon OPEN sign */}
      <Box p={[7.5, 8.6, -8.4]} s={[5.4, 1.9, 0.25]} c="#111827" rough={0.6} />
      <Box p={[7.5, 8.6, -8.22]} s={[4.8, 1.35, 0.1]} c="#F472B6" e="#EC4899" ei={2.4 * buzz} />
      <pointLight position={[7.5, 8.6, -5]} intensity={26 * buzz} distance={24} decay={2} color="#F9A8D4" />
      {[-8.5, -6.2].map((x, i) => (
        <group key={i} position={[x, 0, -6.5]}>
          <Cyl p={[0, 1.5, 0]} rt={1.05} h={3.0} c="#2F3B2F" seg={16} metal={0.3} rough={0.6} />
          <Cyl p={[0, 3.1, 0]} rt={1.15} h={0.22} c="#243024" seg={16} />
        </group>
      ))}
      {[[-3, 3.5], [4.5, 5], [0.5, -2]].map(([x, z], i) => (
        <mesh key={i} position={[x, 0.03, z]} rotation={[-Math.PI / 2, 0, 0]}>
          <circleGeometry args={[1.7 - i * 0.3, 22]} />
          <meshStandardMaterial color="#2B3A4A" roughness={0.12} metalness={0.55} />
        </mesh>
      ))}
      <pointLight position={[-4, 9, 7]} intensity={34} distance={36} decay={2} color="#BFD4FF" />
      {fx?.map((f) => <ScienceFxMesh key={f.id} fx={f} />)}
    </group>
  );
};

/** Town square stage for Founders' Day: platform, podium, projector screen,
 * bunting, stalls. Actors stand on platform y=1.2 (keyframe y offset). */
export const SquareEnvironment: React.FC<{ fx?: ScienceFx[] }> = ({ fx }) => (
  <group>
    <Box p={[0, -0.3, 2]} s={[56, 0.6, 40]} c="#8A9A5B" rough={1} />
    <Box p={[0, 0.6, -6]} s={[26, 1.2, 10]} c="#7C4A2D" rough={0.85} shadow />
    <Box p={[0, 1.28, -6]} s={[26.4, 0.18, 10.4]} c="#96613C" rough={0.8} />
    {/* projector screen */}
    <Box p={[0, 7.6, -10.6]} s={[13, 7.4, 0.35]} c="#111827" rough={0.6} />
    <Box p={[0, 7.6, -10.38]} s={[12.2, 6.7, 0.1]} c="#F8FAFC" e="#E2E8F0" ei={0.5} />
    {/* podium */}
    <group position={[-4.5, 1.37, -4.5]}>
      <Box p={[0, 1.5, 0]} s={[1.9, 3.0, 1.4]} c="#5B3A29" rough={0.7} shadow />
      <Box p={[0, 3.1, 0]} s={[2.2, 0.22, 1.7]} c="#7C4A2D" rough={0.65} />
      <Cyl p={[0.4, 3.75, 0]} rt={0.05} h={1.1} c="#1F2430" seg={8} />
      <Ball p={[0.4, 4.35, 0]} rad={0.17} c="#2A2F3D" rough={0.5} />
    </group>
    {/* bunting */}
    {Array.from({ length: 21 }).map((_, i) => {
      const x = -20 + i * 2;
      const y = 12.4 - Math.cos((i / 20) * Math.PI * 2) * 0.8;
      const cols = ['#EF4444', '#F8FAFC', '#38BDF8', '#FACC15'];
      return <Box key={i} p={[x, y, -2]} s={[0.9, 1.25, 0.08]} c={cols[i % 4]} rough={0.8} />;
    })}
    {/* stalls */}
    {[-15, 15].map((x, i) => (
      <group key={i} position={[x, 0, -4]}>
        <Box p={[0, 1.6, 0]} s={[6, 3.2, 3.4]} c="#F5EFE0" rough={0.85} shadow />
        <Box p={[0, 4.1, 0]} s={[6.8, 0.35, 4.2]} c={i ? '#0F766E' : '#B91C1C'} rough={0.8} />
        {[-2.6, 2.6].map((px) => (
          <Cyl key={px} p={[px, 2.0, 1.7]} rt={0.14} h={4.0} c="#7C4A2D" seg={8} />
        ))}
      </group>
    ))}
    <pointLight position={[0, 14, 10]} intensity={90} distance={60} decay={2} color="#FFE9BC" />
    {fx?.map((f) => <ScienceFxMesh key={f.id} fx={f} />)}
  </group>
);

/** Basketball court: asphalt, hoop, painted lines. */
export const CourtEnvironment: React.FC<{ fx?: ScienceFx[] }> = ({ fx }) => (
  <group>
    <Box p={[0, -0.3, 0]} s={[48, 0.6, 36]} c="#3F4756" rough={0.95} />
    <mesh position={[0, 0.03, -2]} rotation={[-Math.PI / 2, 0, 0]}>
      <ringGeometry args={[3.4, 3.75, 36]} />
      <meshStandardMaterial color="#F8FAFC" roughness={0.8} />
    </mesh>
    <Box p={[0, 0.03, -2]} s={[30, 0.04, 0.35]} c="#F8FAFC" rough={0.8} />
    <group position={[7.5, 0, -7]}>
      <Cyl p={[0, 5.5, 0]} rt={0.22} h={11} c="#64748B" seg={12} metal={0.5} rough={0.4} />
      <Box p={[0, 10.6, 0.9]} s={[3.4, 2.3, 0.18]} c="#F8FAFC" rough={0.5} shadow />
      <Box p={[0, 10.4, 1.02]} s={[1.5, 1.1, 0.06]} c="#F97316" rough={0.5} />
      <mesh position={[0, 9.35, 1.75]} rotation={[Math.PI / 2, 0, 0]}>
        <torusGeometry args={[0.62, 0.06, 10, 24]} />
        <meshStandardMaterial color="#DC2626" roughness={0.4} metalness={0.5} />
      </mesh>
    </group>
    <Box p={[0, 7, -15]} s={[56, 15, 0.6]} c="#274156" rough={1} />
    <pointLight position={[0, 13, 9]} intensity={80} distance={55} decay={2} color="#FFE9BC" />
    {fx?.map((f) => <ScienceFxMesh key={f.id} fx={f} />)}
  </group>
);
