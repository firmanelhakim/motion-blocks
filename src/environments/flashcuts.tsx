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
      <group position={[-6.1, 1.6, 6]} rotation={[0.12, sweep, 0]}>
        <mesh position={[0, 0.9, -7]} rotation={[Math.PI / 2 + 0.1, 0, 0]}>
          <coneGeometry args={[3.1, 15, 24, 1, true]} />
          <meshBasicMaterial color="#DCE9F5" transparent opacity={0.035} depthWrite={false} side={2} />
        </mesh>
        <Ball p={[0, 0, 0]} rad={0.32} c="#FFF3C4" e="#FDE68A" ei={3} />
      </group>
      <pointLight position={[-6.1, 1.8, 6]} intensity={60} distance={34} decay={2} color="#FFE9B8" />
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
