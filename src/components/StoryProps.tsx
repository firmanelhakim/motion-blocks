import React, { useMemo } from 'react';
import * as THREE from 'three';
import { useCurrentFrame, useVideoConfig } from 'remotion';

/**
 * Pilot props for the story Scene 1 (2026-12-15): the birthday letter
 * (cream paper, typewriter text, cracked red wax seal) and the friend's lit
 * birthday cake. Both are pure functions of frame (candle flicker only),
 * sized in studs for the R6 cast (~5.9 studs tall): the letter is
 * 1.55 x 2.15 at scale 1, the cake plate is ~2.1 across.
 */

type V3 = [number, number, number];

/** Tapered cylinder limb segment between two points (forearms/wrists). */
const Limb: React.FC<{ from: V3; to: V3; r1: number; r2: number; color: string; emissive?: number }> = ({
  from, to, r1, r2, color, emissive = 0,
}) => {
  const { mid, quat, len } = useMemo(() => {
    const a = new THREE.Vector3(...from);
    const b = new THREE.Vector3(...to);
    const dir = b.clone().sub(a);
    const length = dir.length();
    const q = new THREE.Quaternion().setFromUnitVectors(
      new THREE.Vector3(0, 1, 0),
      dir.clone().normalize()
    );
    return { mid: a.add(b).multiplyScalar(0.5).toArray() as V3, quat: q, len: length };
  }, [from, to]);
  return (
    <mesh position={mid} quaternion={quat} castShadow receiveShadow>
      <cylinderGeometry args={[r2, r1, len, 14]} />
      <meshStandardMaterial color={color} roughness={0.55} emissive={color} emissiveIntensity={emissive} />
    </mesh>
  );
};

export interface LetterText {
  header?: string;
  lines?: string[];
  name?: string[];
  handwritten?: boolean;
}

function letterTexture(text: LetterText = {}): THREE.CanvasTexture {
  const c = document.createElement('canvas');
  c.width = 1024;
  c.height = 1420;
  const ctx = c.getContext('2d')!;
  // Aged cream paper with a soft vignette and faint fold lines.
  const grad = ctx.createRadialGradient(512, 640, 200, 512, 710, 1050);
  grad.addColorStop(0, '#FDF6E3');
  grad.addColorStop(0.75, '#F7ECD2');
  grad.addColorStop(1, '#EAD9B8');
  ctx.fillStyle = grad;
  ctx.fillRect(0, 0, 1024, 1420);
  ctx.strokeStyle = 'rgba(146,110,60,0.18)';
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(0, 473);
  ctx.lineTo(1024, 473);
  ctx.moveTo(0, 947);
  ctx.lineTo(1024, 947);
  ctx.stroke();
  // Letterhead.
  ctx.textAlign = 'center';
  ctx.fillStyle = '#8A6D3B';
  ctx.font = '600 44px "Courier New", "Liberation Mono", monospace';
  if (text.header) ctx.fillText(text.header.split('').join(' '), 512, 150);
  ctx.strokeStyle = 'rgba(138,109,59,0.55)';
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(212, 195);
  ctx.lineTo(812, 195);
  ctx.stroke();
  // The typed message — typewriter font, as scripted.
  ctx.fillStyle = '#26221C';
  const bodyFont = text.handwritten
    ? 'italic 700 78px "Comic Sans MS", "Segoe Print", cursive'
    : '700 74px "Courier New", "Liberation Mono", monospace';
  ctx.font = bodyFont;
  (text.lines ?? []).forEach((ln, i) => ctx.fillText(ln, 512, 520 + i * 105));
  ctx.font = text.handwritten
    ? 'italic 900 128px "Comic Sans MS", "Segoe Print", cursive'
    : '900 138px "Courier New", "Liberation Mono", monospace';
  ctx.fillStyle = '#171410';
  (text.name ?? []).forEach((ln, i) => ctx.fillText(ln, 512, 830 + i * 155));
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return tex;
}


/** Half of a wax seal: semicircle whose straight edge is a jagged crack. */
function sealHalfGeometry(): THREE.ExtrudeGeometry {
  const r = 0.185;
  const shape = new THREE.Shape();
  shape.absarc(0, 0, r, Math.PI / 2, Math.PI * 1.5, false);
  // Jagged crack edge back up the diameter (bottom -> top).
  const teeth = 7;
  for (let i = 1; i <= teeth; i++) {
    const y = -r + (2 * r * i) / teeth;
    const x = (i % 2 === 0 ? 1 : -1) * 0.035 * (i === teeth ? 0 : 1);
    shape.lineTo(x, y);
  }
  const geo = new THREE.ExtrudeGeometry(shape, {
    depth: 0.055,
    bevelEnabled: true,
    bevelThickness: 0.018,
    bevelSize: 0.016,
    bevelSegments: 2,
    curveSegments: 24,
  });
  return geo;
}

/** The opened birthday letter. Origin at paper centre, facing +Z. */
export const LetterProp: React.FC<{
  position?: V3;
  rotation?: V3;
  scale?: number;
  /** When set, skin-tone fingers wrap the paper edges (held letter). */
  gripColor?: string;
  text?: LetterText;
}> = ({ position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, gripColor, text }) => {
  const tex = useMemo(() => letterTexture(text), [text?.header, text?.lines?.join('|'), text?.name?.join('|'), text?.handwritten]);
  const sealHalfGeo = useMemo(sealHalfGeometry, []);
  return (
    <group position={position} rotation={rotation} scale={scale}>
      {/* Envelope peeking out behind, slightly rotated. */}
      <mesh position={[0.05, -0.42, -0.06]} rotation={[0, 0, -0.04]} castShadow>
        <boxGeometry args={[1.7, 1.12, 0.04]} />
        <meshStandardMaterial color="#EFE0BC" roughness={0.9} emissive="#EFE0BC" emissiveIntensity={0.22} />
      </mesh>
      {/* Paper: thin box, printed face on +Z. Slight emissive so the text
          stays readable in the night set (lantern light justification). */}
      <mesh castShadow>
        <boxGeometry args={[1.55, 2.15, 0.035]} />
        <meshStandardMaterial color="#F3E8CC" roughness={0.92} />
      </mesh>
      <mesh position={[0, 0, 0.021]}>
        <planeGeometry args={[1.55, 2.15]} />
        <meshStandardMaterial
          map={tex}
          emissive="#FFFFFF"
          emissiveMap={tex}
          emissiveIntensity={0.38}
          roughness={0.92}
        />
      </mesh>
      {/* Fingers wrapping the paper edges + thumbs low on the front */}
      {gripColor &&
        [-1, 1].map((sd) => (
          <group key={sd}>
            {/* wrist bridge: palm up-back to the real sleeve end, so
                sleeve -> wrist -> palm -> fingers is continuous */}
            <mesh position={[sd * 0.9, -0.1, -0.12]} rotation={[0.35, 0, sd * -0.15]} castShadow>
              <boxGeometry args={[0.34, 0.62, 0.36]} />
              <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.16} />
            </mesh>
            {/* palm block behind the edge, mostly hidden by the paper */}
            <mesh position={[sd * 0.86, -0.32, -0.05]} castShadow>
              <boxGeometry args={[0.24, 0.72, 0.16]} />
              <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.16} />
            </mesh>
            {[-0.06, -0.23, -0.4, -0.57].map((fy, fi) => (
              <mesh
                key={fi}
                position={[sd * 0.77, fy, 0.035]}
                rotation={[0, 0, Math.PI / 2 + sd * (0.06 + fi * 0.04)]}
                castShadow
              >
                <capsuleGeometry args={[0.06, 0.17, 4, 10]} />
                <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.16} />
              </mesh>
            ))}
            <mesh position={[sd * 0.68, -0.72, 0.05]} rotation={[0, 0, Math.PI / 2 + sd * 0.7]} castShadow>
              <capsuleGeometry args={[0.06, 0.13, 4, 10]} />
              <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.16} />
            </mesh>
          </group>
        ))}
      {/* Cracked red wax seal: two extruded half-discs with a jagged crack
          edge, split apart with a visible gap — reads as cracked wax, not
          a blob, at phone size. */}
      <group position={[0, -0.66, 0.045]} scale={1.02}>
        <mesh geometry={sealHalfGeo} position={[-0.075, 0.035, 0]} rotation={[0, 0, 0.16]} castShadow>
          <meshStandardMaterial color="#E8262F" roughness={0.32} emissive="#8F1218" emissiveIntensity={0.35} />
        </mesh>
        <mesh geometry={sealHalfGeo} position={[0.075, -0.035, 0]} rotation={[0, Math.PI, -0.13]} castShadow>
          <meshStandardMaterial color="#D61E28" roughness={0.32} emissive="#8F1218" emissiveIntensity={0.35} />
        </mesh>
      </group>
    </group>
  );
};

/** the friend's birthday cake: two tiers, five lit candles. Origin at plate centre. */
export const CakeProp: React.FC<{
  position?: V3;
  rotation?: V3;
  scale?: number;
  gripColor?: string;
  sleeveColor?: string;
  /** Oversized palms/fingers/forearms so support reads at phone size. */
  bigGrip?: boolean;
  /** Stronger candle point light (reveal: candles carry the friend's face). */
  candleBoost?: boolean;
  /** Waiter one-palm carry: a single flat palm slab under the plate
      centre, extending back to meet the holder's real raised hand block
      (arm pose in R6Character 'holdCake'). No tray, no prop forearms. */
  waiter?: boolean;
  /** Two-hand waist carry (reveal iteration 7): skin wrist blocks run
      from the holder's real hand-block tips (cake-local ≈ [±0.99,0.44,
      -0.62]) down-forward to palms flat under the plate, fingers over
      the front rim. Sleeve → forearm → wrist → palm → plate is one
      continuous silhouette from the reveal camera. */
  carry?: boolean;
  /** Side-grip carry (reveal iteration 8): palms vertical against the
      plate sides near the torso, fingers over the top rim pointing
      inward, slim denim forearms running back to the real sleeves.
      Hand-to-plate contact is a single unambiguous silhouette. */
  sideGrip?: boolean;
  /** Offered-toward-camera carry (reveal iteration 9): LARGE palms
      under the front rim, big fingers over the rim, slim tapered
      forearms back to the raised real sleeves. Hands are big in
      frame so contact is unambiguous at phone size. */
  offer?: boolean;
}> = ({ position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, gripColor, sleeveColor, bigGrip = false, candleBoost = false, waiter = false, carry = false, sideGrip = false, offer = false }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const candles: Array<[number, number, string]> = [
    [-0.42, 0.18, '#EC4899'],
    [-0.2, -0.3, '#38BDF8'],
    [0.02, 0.34, '#FACC15'],
    [0.26, -0.26, '#A78BFA'],
    [0.46, 0.16, '#34D399'],
  ];
  return (
    <group position={position} rotation={rotation} scale={scale}>
      {/* Reveal carry (bigGrip): cake sits on a wooden TRAY; both
          forearms run under the tray sides, palms flat under the tray
          front corners, fingers curling up over the tray's front edge.
          Support silhouette reads at phone size; nothing floats. */}
      {gripColor && bigGrip && (
        <group>
          {/* tray board under the plate */}
          <mesh position={[0, -0.1, 0.08]} castShadow receiveShadow>
            <boxGeometry args={[2.35, 0.13, 2.0]} />
            <meshStandardMaterial color="#8A5A33" roughness={0.75} />
          </mesh>
          <mesh position={[0, -0.19, 0.08]} castShadow receiveShadow>
            <boxGeometry args={[2.15, 0.07, 1.8]} />
            <meshStandardMaterial color="#6B4226" roughness={0.8} />
          </mesh>
          {[-1, 1].map((sd) => (
            <group key={sd}>
              {/* forearm (denim sleeve) under the tray side, running
                  back to the holder's real arms */}
              <mesh position={[sd * 0.72, -0.45, -0.55]} rotation={[0.16, sd * 0.08, 0]} castShadow receiveShadow>
                <boxGeometry args={[0.62, 0.56, 2.5]} />
                <meshStandardMaterial color={sleeveColor ?? gripColor} roughness={0.6} />
              </mesh>
              {/* palm flat under the tray front corner, in contact */}
              <mesh position={[sd * 0.68, -0.32, 0.55]} castShadow receiveShadow>
                <boxGeometry args={[1.05, 0.34, 1.15]} />
                <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.1} />
              </mesh>
              {/* fingers curling up over the tray front edge, spaced so
                  the tray edge shows between them */}
              {[0.38, 0.66, 0.94].map((fx, fi) => (
                <mesh key={fi} position={[sd * fx, -0.08, 1.06]} rotation={[0.35, 0, sd * 0.08]} castShadow>
                  <capsuleGeometry args={[0.115, 0.3, 4, 10]} />
                  <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.1} />
                </mesh>
              ))}
            </group>
          ))}
        </group>
      )}
      {/* Waiter carry: ONE palm flat under the plate centre. The slab
          runs back (-Z, toward the holder) so its rear half overlaps the
          real skin hand block at the end of the raised denim arm —
          sleeve → hand → palm → plate is one continuous silhouette.
          Fingers curl the front rim; thumb braces the side. */}
      {gripColor && waiter && (
        <group>
          <mesh position={[0, -0.17, -0.28]} castShadow receiveShadow>
            <boxGeometry args={[1.0, 0.24, 1.5]} />
            <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.16} />
          </mesh>
          {/* heel of the hand, thicker where it meets the wrist/hand block */}
          <mesh position={[0, -0.24, -0.85]} castShadow receiveShadow>
            <boxGeometry args={[0.92, 0.38, 0.55]} />
            <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.16} />
          </mesh>
          {/* fingers over the front rim, spaced so the rim shows between */}
          {[-0.42, -0.14, 0.14, 0.42].map((fx, fi) => (
            <mesh
              key={fi}
              position={[fx, 0.02, Math.sqrt(Math.max(0.05, 1.02 * 1.02 - fx * fx)) - 0.03]}
              rotation={[0.55, 0, fx * 0.25]}
              castShadow
            >
              <capsuleGeometry args={[0.115, 0.15, 4, 10]} />
              <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.16} />
            </mesh>
          ))}
          {/* thumb bracing the near-right rim (left-hand carry) */}
          <mesh position={[0.8, -0.04, 0.34]} rotation={[0.3, 0, -0.85]} castShadow>
            <capsuleGeometry args={[0.1, 0.26, 4, 10]} />
            <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.16} />
          </mesh>
        </group>
      )}
      {/* Two-hand waist carry: wrist blocks bridge the real hand tips
          to palms flat under the plate; fingers curl the front rim.
          Skin is lit by the candles above, so the support reads in
          silhouette against the dark dress/legs behind it. */}
      {gripColor && carry &&
        [-1, 1].map((sd) => (
          <group key={sd}>
            {/* denim forearm sleeve covering the skin arm segment,
                running from the real sleeve down to the palm; a thin
                skin cuff shows where it meets the hand */}
            <mesh position={[sd * 1.22, 0.88, -0.88]} rotation={[-0.65, 0, sd * 0.35]} castShadow receiveShadow>
              <boxGeometry args={[0.8, 1.3, 0.8]} />
              <meshStandardMaterial color={sleeveColor ?? gripColor} roughness={0.55} />
            </mesh>
            <mesh position={[sd * 0.92, 0.3, -0.42]} rotation={[-0.5, 0, sd * 0.4]} castShadow receiveShadow>
              <boxGeometry args={[0.52, 0.3, 0.52]} />
              <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.14} />
            </mesh>
            {/* palm flat under the plate, top face in contact */}
            <mesh position={[sd * 0.55, -0.2, 0.1]} castShadow receiveShadow>
              <boxGeometry args={[0.8, 0.22, 1.05]} />
              <meshStandardMaterial color={gripColor} roughness={0.55} emissive={gripColor} emissiveIntensity={0.05} />
            </mesh>
            {/* fingers curling up over the front rim, spaced */}
            {[0.28, 0.55, 0.82].map((fx, fi) => (
              <mesh
                key={fi}
                position={[sd * fx, 0.03, Math.sqrt(Math.max(0.05, 1.04 * 1.04 - fx * fx)) - 0.04]}
                rotation={[0.55, 0, sd * 0.18]}
                castShadow
              >
                <capsuleGeometry args={[0.115, 0.18, 4, 10]} />
                <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.05} />
              </mesh>
            ))}
          </group>
        ))}
      {/* Forearms + palms under the plate + fingers curling the front rim,
          so the cake is visibly supported, never floating. */}
      {gripColor && sideGrip &&
        [-1, 1].map((sd) => (
          <group key={sd}>
            {/* slim denim forearm from the real sleeve to the palm */}
            <mesh position={[sd * 1.28, 0.55, -0.55]} rotation={[0.5, 0, sd * 0.22]} castShadow receiveShadow>
              <boxGeometry args={[0.82, 0.82, 1.7]} />
              <meshStandardMaterial color={sleeveColor ?? gripColor} roughness={0.55} />
            </mesh>
            {/* skin cuff where forearm meets palm */}
            <mesh position={[sd * 1.14, 0.08, -0.38]} rotation={[0.4, 0, sd * 0.15]} castShadow receiveShadow>
              <boxGeometry args={[0.44, 0.44, 0.5]} />
              <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.12} />
            </mesh>
            {/* palm flat against the plate side, in contact with rim */}
            <mesh position={[sd * 1.06, -0.02, 0.05]} castShadow receiveShadow>
              <boxGeometry args={[0.3, 0.74, 1.12]} />
              <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.12} />
            </mesh>
            {/* fingers over the top rim, pointing inward, spaced so
                the rim shows between them */}
            {[-0.34, 0, 0.34].map((fz, fi) => (
              <mesh
                key={fi}
                position={[sd * 0.94, 0.17, fz]}
                rotation={[0, 0, sd * (Math.PI / 2 - 0.35)]}
                castShadow
              >
                <capsuleGeometry args={[0.12, 0.26, 4, 10]} />
                <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.12} />
              </mesh>
            ))}
            {/* thumb bracing the front of the rim */}
            <mesh position={[sd * 0.82, -0.05, 0.72]} rotation={[0.9, 0, sd * 0.5]} castShadow>
              <capsuleGeometry args={[0.09, 0.22, 4, 10]} />
              <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.12} />
            </mesh>
          </group>
        ))}
      {gripColor && offer &&
        [-1, 1].map((sd) => (
          <group key={sd}>
            {/* slim denim forearm: real hand tip (cake-local
                ≈ [±1.03,0.32,-0.14]) to wrist above the palm */}
            <Limb from={[sd * 1.2, 0.5, -0.4]} to={[sd * 0.58, -0.1, 0.45]} r1={0.46} r2={0.38} color={sleeveColor ?? gripColor} />
            {/* skin wrist */}
            <Limb from={[sd * 0.62, -0.08, 0.4]} to={[sd * 0.55, -0.16, 0.5]} r1={0.3} r2={0.27} color={gripColor} emissive={0.1} />
            {/* LARGE palm flat under the plate front, top in contact */}
            <mesh position={[sd * 0.52, -0.2, 0.5]} rotation={[0.12, sd * -0.25, 0]} castShadow receiveShadow>
              <boxGeometry args={[0.78, 0.24, 0.95]} />
              <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.1} />
            </mesh>
            {/* BIG fingers over the front rim, spaced, rim shows between */}
            {[0.24, 0.52, 0.8].map((fx, fi) => (
              <mesh
                key={fi}
                position={[sd * fx, 0.06, Math.sqrt(Math.max(0.05, 1.2 * 1.2 - fx * fx)) - 0.02]}
                rotation={[0.6, 0, sd * 0.15]}
                castShadow
              >
                <capsuleGeometry args={[0.14, 0.24, 4, 12]} />
                <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.1} />
              </mesh>
            ))}
            {/* thumb bracing the side rim */}
            <mesh position={[sd * 1.0, -0.02, 0.42]} rotation={[0.4, 0, sd * -0.7]} castShadow>
              <capsuleGeometry args={[0.12, 0.3, 4, 12]} />
              <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.1} />
            </mesh>
          </group>
        ))}
      {gripColor && !bigGrip && !waiter && !carry && !sideGrip && !offer &&
        [-1, 1].map((sd) => (
          <group key={sd}>
            {/* forearm (sleeve) running back-down to the holder's arms */}
            <mesh
              position={[sd * 0.6, -0.26, -0.55]}
              rotation={[0.38, sd * 0.14, 0]}
              castShadow
              receiveShadow
            >
              <boxGeometry args={[0.42, 0.38, 1.35]} />
              <meshStandardMaterial color={sleeveColor ?? gripColor} roughness={0.6} />
            </mesh>
            {/* palm flat under the plate, in contact with its underside */}
            <mesh
              position={[sd * 0.52, -0.11, 0.22]}
              castShadow
              receiveShadow
            >
              <boxGeometry args={[0.74, 0.19, 0.92]} />
              <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.12} />
            </mesh>
            {/* fingers curling up over the front rim */}
            {[0.34, 0.56, 0.78].map((fx, fi) => (
              <mesh
                key={fi}
                position={[sd * fx, 0.03, Math.sqrt(Math.max(0.05, 1.02 * 1.02 - fx * fx)) - 0.04]}
                rotation={[0.5, 0, sd * 0.15]}
                castShadow
              >
                <capsuleGeometry args={[0.078, 0.2, 4, 10]} />
                <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.12} />
              </mesh>
            ))}
          </group>
        ))}
      {/* Plate */}
      <mesh position={[0, 0.03, 0]} castShadow receiveShadow>
        <cylinderGeometry args={[1.2, 0.92, 0.1, 28]} />
        <meshStandardMaterial color="#F1F5F9" roughness={0.3} metalness={0.15} emissive="#94A3B8" emissiveIntensity={0.18} />
      </mesh>
      {/* Bottom tier — chocolate with pink frosting top */}
      <mesh position={[0, 0.36, 0]} castShadow>
        <cylinderGeometry args={[0.88, 0.88, 0.58, 28]} />
        <meshStandardMaterial color="#7C4A2D" roughness={0.7} />
      </mesh>
      <mesh position={[0, 0.68, 0]} castShadow>
        <cylinderGeometry args={[0.92, 0.9, 0.1, 28]} />
        <meshStandardMaterial color="#F9A8D4" roughness={0.5} />
      </mesh>
      {/* Frosting drips around the bottom tier rim */}
      {Array.from({ length: 14 }).map((_, i) => {
        const a = (i / 14) * Math.PI * 2;
        return (
          <mesh
            key={i}
            position={[Math.cos(a) * 0.9, 0.58 - (i % 3) * 0.05, Math.sin(a) * 0.9]}
            scale={[1, 1.6 + (i % 3) * 0.5, 1]}
          >
            <sphereGeometry args={[0.075, 10, 8]} />
            <meshStandardMaterial color="#F9A8D4" roughness={0.5} />
          </mesh>
        );
      })}
      {/* Top tier — cream with white frosting */}
      <mesh position={[0, 0.98, 0]} castShadow>
        <cylinderGeometry args={[0.62, 0.62, 0.52, 28]} />
        <meshStandardMaterial color="#FDE68A" roughness={0.7} />
      </mesh>
      <mesh position={[0, 1.27, 0]} castShadow>
        <cylinderGeometry args={[0.66, 0.64, 0.09, 28]} />
        <meshStandardMaterial color="#FFF7ED" roughness={0.5} />
      </mesh>
      {/* Cherries */}
      {Array.from({ length: 6 }).map((_, i) => {
        const a = (i / 6) * Math.PI * 2 + 0.4;
        return (
          <mesh key={i} position={[Math.cos(a) * 0.5, 1.36, Math.sin(a) * 0.5]}>
            <sphereGeometry args={[0.09, 12, 10]} />
            <meshStandardMaterial color="#DC2626" roughness={0.25} />
          </mesh>
        );
      })}
      {/* Candles + flames */}
      {candles.map(([x, z, col], i) => {
        const flick = 1 + Math.sin(t * 11 + i * 2.4) * 0.13 + Math.sin(t * 23 + i) * 0.06;
        return (
          <group key={i} position={[x, 1.31, z]}>
            <mesh position={[0, 0.21, 0]} castShadow>
              <cylinderGeometry args={[0.045, 0.045, 0.42, 10]} />
              <meshStandardMaterial color={col} roughness={0.45} />
            </mesh>
            <mesh position={[0, 0.45, 0]}>
              <cylinderGeometry args={[0.05, 0.05, 0.05, 10]} />
              <meshStandardMaterial color="#FFFFFF" roughness={0.45} />
            </mesh>
            {/* Flame: emissive teardrop, deterministic flicker */}
            <mesh position={[Math.sin(t * 9 + i * 1.7) * 0.012, 0.58, 0]} scale={[flick, flick * 1.25, flick]}>
              <coneGeometry args={[0.055, 0.2, 10]} />
              <meshStandardMaterial
                color="#FDBA74"
                emissive="#F97316"
                emissiveIntensity={2.6}
                roughness={0.4}
              />
            </mesh>
            <mesh position={[0, 0.54, 0]} scale={[flick, flick, flick]}>
              <sphereGeometry args={[0.035, 10, 8]} />
              <meshStandardMaterial color="#FEF3C7" emissive="#FDE68A" emissiveIntensity={3.2} />
            </mesh>
          </group>
        );
      })}
      {/* Candle glow on the holder's face / surroundings */}
      <pointLight position={[0, 2.2, 0.75]} intensity={candleBoost ? 0.6 : 2.3} distance={candleBoost ? 6.5 : 8} decay={2} color="#FFD9A0" />
    </group>
  );
};

/** Phone held in one hand: body, lit screen, palm behind, fingers wrapping
 * both edges, thumb on the front. Origin at phone centre, screen facing +Z.
 * The wrist/forearm is the character's real arm (anim 'holdPhone'). */
export const PhoneProp: React.FC<{
  position?: V3;
  rotation?: V3;
  scale?: number;
  gripColor?: string;
  screenColor?: string;
  recording?: boolean;
}> = ({ position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, gripColor, screenColor = '#B9D2EC', recording = false }) => (
  <group position={position} rotation={rotation} scale={scale}>
    <mesh castShadow>
      <boxGeometry args={[0.62, 1.18, 0.09]} />
      <meshStandardMaterial color="#0A0A0F" roughness={0.35} metalness={0.3} />
    </mesh>
    <mesh position={[0, 0, 0.055]}>
      <boxGeometry args={[0.52, 1.04, 0.02]} />
      <meshStandardMaterial color={screenColor} emissive={screenColor} emissiveIntensity={0.75} roughness={0.4} />
    </mesh>
    {recording && (
      <mesh position={[0.17, 0.42, 0.075]}>
        <sphereGeometry args={[0.055, 10, 8]} />
        <meshStandardMaterial color="#EF4444" emissive="#EF4444" emissiveIntensity={2.5} />
      </mesh>
    )}
    {gripColor && (
      <group>
        {/* palm flat behind the phone, in contact with its back */}
        <mesh position={[0.02, -0.18, -0.13]} castShadow>
          <boxGeometry args={[0.58, 0.78, 0.16]} />
          <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.14} />
        </mesh>
        {/* fingers wrapping the left edge onto the front */}
        {[-0.02, -0.22, -0.42].map((fy, fi) => (
          <mesh key={fi} position={[-0.3, fy, 0.02]} rotation={[0, 0, Math.PI / 2 - 0.15]} castShadow>
            <capsuleGeometry args={[0.065, 0.16, 4, 10]} />
            <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.14} />
          </mesh>
        ))}
        {/* thumb up the right front edge */}
        <mesh position={[0.3, -0.12, 0.05]} rotation={[0, 0, 0.25]} castShadow>
          <capsuleGeometry args={[0.065, 0.3, 4, 10]} />
          <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.14} />
        </mesh>
      </group>
    )}
  </group>
);

/** Crumpled letter: faceted paper ball with a red seal fragment, gripped
 * between two palms. Origin at ball centre. */
export const CrumpledLetter: React.FC<{
  position?: V3;
  rotation?: V3;
  scale?: number;
  gripColor?: string;
}> = ({ position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, gripColor }) => (
  <group position={position} rotation={rotation} scale={scale}>
    <mesh castShadow>
      <icosahedronGeometry args={[0.34, 1]} />
      <meshStandardMaterial color="#F3E8CC" roughness={0.95} flatShading emissive="#F3E8CC" emissiveIntensity={0.12} />
    </mesh>
    <mesh position={[0.14, 0.16, 0.24]} rotation={[0.6, 0.4, 0.3]} castShadow>
      <icosahedronGeometry args={[0.15, 0]} />
      <meshStandardMaterial color="#E8262F" roughness={0.4} flatShading emissive="#8F1218" emissiveIntensity={0.3} />
    </mesh>
    {gripColor &&
      [-1, 1].map((sd) => (
        <mesh key={sd} position={[sd * 0.36, -0.05, -0.02]} rotation={[0, 0, sd * 0.3]} castShadow>
          <boxGeometry args={[0.22, 0.62, 0.5]} />
          <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.14} />
        </mesh>
      ))}
  </group>
);

/** Sealed cream envelope with intact red wax seal. Origin centre, +Z front. */
export const EnvelopeProp: React.FC<{ position?: V3; rotation?: V3; scale?: number; gripColor?: string }> = ({
  position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, gripColor,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <mesh castShadow>
      <boxGeometry args={[1.7, 1.12, 0.05]} />
      <meshStandardMaterial color="#F3E8CC" roughness={0.9} emissive="#F3E8CC" emissiveIntensity={0.18} />
    </mesh>
    <mesh position={[0, 0.28, 0.035]} rotation={[0, 0, Math.PI / 4]}>
      <boxGeometry args={[1.22, 1.22, 0.02]} />
      <meshStandardMaterial color="#EAD9B8" roughness={0.9} emissive="#EAD9B8" emissiveIntensity={0.15} />
    </mesh>
    <mesh position={[0, 0, 0.07]} rotation={[Math.PI / 2, 0, 0]} castShadow>
      <cylinderGeometry args={[0.21, 0.23, 0.07, 20]} />
      <meshStandardMaterial color="#D61E28" roughness={0.35} emissive="#8F1218" emissiveIntensity={0.3} />
    </mesh>
    {gripColor && [-1, 1].map((sd) => (
      <group key={sd}>
        <mesh position={[sd * 0.88, -0.25, -0.06]} castShadow>
          <boxGeometry args={[0.24, 0.66, 0.18]} />
          <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.14} />
        </mesh>
        {[-0.08, -0.26, -0.44].map((fy, fi) => (
          <mesh key={fi} position={[sd * 0.8, fy, 0.04]} rotation={[0, 0, Math.PI / 2 + sd * 0.1]} castShadow>
            <capsuleGeometry args={[0.06, 0.16, 4, 10]} />
            <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.14} />
          </mesh>
        ))}
      </group>
    ))}
  </group>
);

/** Small wrapped gift box with ribbon, held two-handed. */
export const GiftBoxProp: React.FC<{ position?: V3; rotation?: V3; scale?: number; gripColor?: string }> = ({
  position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, gripColor,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <mesh castShadow><boxGeometry args={[0.95, 0.7, 0.7]} />
      <meshStandardMaterial color="#7C3AED" roughness={0.55} /></mesh>
    <mesh position={[0, 0.38, 0]} castShadow><boxGeometry args={[1.02, 0.14, 0.77]} />
      <meshStandardMaterial color="#5B21B6" roughness={0.55} /></mesh>
    <mesh position={[0, 0, 0]}><boxGeometry args={[0.18, 0.86, 0.78]} />
      <meshStandardMaterial color="#FACC15" roughness={0.4} emissive="#FACC15" emissiveIntensity={0.15} /></mesh>
    <mesh position={[0, 0, 0]}><boxGeometry args={[1.03, 0.86, 0.18]} />
      <meshStandardMaterial color="#FACC15" roughness={0.4} emissive="#FACC15" emissiveIntensity={0.15} /></mesh>
    {gripColor && [-1, 1].map((sd) => (
      <mesh key={sd} position={[sd * 0.42, -0.42, 0.08]} castShadow>
        <boxGeometry args={[0.62, 0.2, 0.72]} />
        <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.14} />
      </mesh>
    ))}
  </group>
);

/** Silver fountain pen held diagonally. */
export const PenProp: React.FC<{ position?: V3; rotation?: V3; scale?: number; gripColor?: string }> = ({
  position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, gripColor,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <group rotation={[0, 0, -0.7]}>
      <mesh castShadow><cylinderGeometry args={[0.07, 0.08, 0.95, 12]} />
        <meshStandardMaterial color="#C0C6CE" roughness={0.25} metalness={0.85} /></mesh>
      <mesh position={[0, -0.58, 0]}><coneGeometry args={[0.07, 0.24, 12]} />
        <meshStandardMaterial color="#E5E7EB" roughness={0.2} metalness={0.9} /></mesh>
      <mesh position={[0, 0.3, 0]}><cylinderGeometry args={[0.085, 0.085, 0.1, 12]} />
        <meshStandardMaterial color="#8A6D3B" roughness={0.3} metalness={0.7} /></mesh>
    </group>
    {gripColor && (
      <mesh position={[0.05, -0.18, -0.1]} castShadow>
        <boxGeometry args={[0.5, 0.62, 0.2]} />
        <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.14} />
      </mesh>
    )}
  </group>
);

/** Coffee mug held two-handed (Pops' shaking hands). */
export const MugProp: React.FC<{ position?: V3; rotation?: V3; scale?: number; gripColor?: string }> = ({
  position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, gripColor,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const shake = Math.sin((frame / fps) * 31) * 0.02;
  return (
    <group position={[position[0] + shake, position[1], position[2]]} rotation={rotation} scale={scale}>
      <mesh castShadow><cylinderGeometry args={[0.34, 0.3, 0.62, 18]} />
        <meshStandardMaterial color="#B91C1C" roughness={0.4} /></mesh>
      <mesh position={[0, 0.3, 0]}><cylinderGeometry args={[0.3, 0.3, 0.04, 18]} />
        <meshStandardMaterial color="#3B2314" roughness={0.25} /></mesh>
      <mesh position={[0.42, 0, 0]} rotation={[0, 0, Math.PI / 2]}>
        <torusGeometry args={[0.2, 0.05, 10, 20]} />
        <meshStandardMaterial color="#B91C1C" roughness={0.4} /></mesh>
      {gripColor && [-1, 1].map((sd) => (
        <mesh key={sd} position={[sd * 0.38, -0.08, 0.02]} castShadow>
          <boxGeometry args={[0.2, 0.55, 0.5]} />
          <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.14} />
        </mesh>
      ))}
    </group>
  );
};

/** Rainbow skateboard. Origin at deck centre; wheels below. */
export const SkateboardProp: React.FC<{ position?: V3; rotation?: V3; scale?: number }> = ({
  position = [0, 0, 0], rotation = [0, 0, 0], scale = 1,
}) => {
  const cols = ['#EF4444', '#F97316', '#FACC15', '#22C55E', '#38BDF8', '#A78BFA'];
  return (
    <group position={position} rotation={rotation} scale={scale}>
      {cols.map((c, i) => (
        <mesh key={i} position={[-0.75 + i * 0.3, 0, 0]} castShadow>
          <boxGeometry args={[0.3, 0.09, 0.72]} />
          <meshStandardMaterial color={c} roughness={0.5} />
        </mesh>
      ))}
      {[-0.62, 0.62].map((x) => [-0.26, 0.26].map((z) => (
        <mesh key={`${x}${z}`} position={[x, -0.16, z]} rotation={[Math.PI / 2, 0, 0]} castShadow>
          <cylinderGeometry args={[0.13, 0.13, 0.1, 14]} />
          <meshStandardMaterial color="#F8FAFC" roughness={0.4} />
        </mesh>
      )))}
    </group>
  );
};

/** Basketball with seams, held or spinning. */
export const BasketballProp: React.FC<{ position?: V3; rotation?: V3; scale?: number; gripColor?: string; spin?: boolean }> = ({
  position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, gripColor, spin = false,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const a = spin ? (frame / fps) * 5 : 0;
  return (
    <group position={position} rotation={rotation} scale={scale}>
      <group rotation={[0, a, 0.4]}>
        <mesh castShadow><sphereGeometry args={[0.52, 24, 18]} />
          <meshStandardMaterial color="#EA580C" roughness={0.65} /></mesh>
        {[0, Math.PI / 2].map((r, i) => (
          <mesh key={i} rotation={[r, 0, 0]}>
            <torusGeometry args={[0.525, 0.018, 8, 36]} />
            <meshStandardMaterial color="#431407" roughness={0.7} /></mesh>
        ))}
        <mesh rotation={[0, Math.PI / 2, 0]}>
          <torusGeometry args={[0.525, 0.018, 8, 36]} />
          <meshStandardMaterial color="#431407" roughness={0.7} /></mesh>
      </group>
      {gripColor && [-1, 1].map((sd) => (
        <mesh key={sd} position={[sd * 0.5, -0.18, 0.05]} castShadow>
          <boxGeometry args={[0.2, 0.6, 0.55]} />
          <meshStandardMaterial color={gripColor} roughness={0.5} emissive={gripColor} emissiveIntensity={0.14} />
        </mesh>
      ))}
    </group>
  );
};

/** Old typewriter with a typed page. Origin at base centre. */
export const TypewriterProp: React.FC<{ position?: V3; rotation?: V3; scale?: number; text?: LetterText }> = ({
  position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, text,
}) => {
  const tex = useMemo(() => letterTexture(text), [text?.lines?.join('|'), text?.name?.join('|')]);
  return (
    <group position={position} rotation={rotation} scale={scale}>
      <mesh position={[0, 0.28, 0]} castShadow><boxGeometry args={[2.2, 0.55, 1.7]} />
        <meshStandardMaterial color="#1F2430" roughness={0.45} metalness={0.4} /></mesh>
      <mesh position={[0, 0.62, -0.35]} rotation={[-0.35, 0, 0]} castShadow>
        <boxGeometry args={[2.0, 0.5, 0.9]} />
        <meshStandardMaterial color="#2A2F3D" roughness={0.45} metalness={0.4} /></mesh>
      {Array.from({ length: 4 }).map((_, r) => Array.from({ length: 9 }).map((_, c) => (
        <mesh key={`${r}-${c}`} position={[-0.8 + c * 0.2, 0.58 + r * 0.02, 0.55 - r * 0.22]}>
          <cylinderGeometry args={[0.07, 0.07, 0.05, 10]} />
          <meshStandardMaterial color="#E5E7EB" roughness={0.4} /></mesh>
      )))}
      <mesh position={[0, 1.05, -0.72]} rotation={[Math.PI / 2, 0, 0]}>
        <cylinderGeometry args={[0.16, 0.16, 2.3, 14]} />
        <meshStandardMaterial color="#111827" roughness={0.6} /></mesh>
      <mesh position={[0, 1.75, -0.85]} rotation={[-0.12, 0, 0]} castShadow>
        <planeGeometry args={[1.5, 1.9]} />
        <meshStandardMaterial map={tex} emissive="#FFFFFF" emissiveMap={tex} emissiveIntensity={0.35} roughness={0.9} side={2} /></mesh>
    </group>
  );
};

/** Canvas-text screen / document insert (phone chat, form, ledger, sign).
 * text.lines = body lines, text.name = big lines, header = title bar. */
export const ScreenProp: React.FC<{
  position?: V3; rotation?: V3; scale?: number; text?: LetterText;
  dark?: boolean; aspect?: number;
}> = ({ position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, text, dark = true, aspect = 0.55 }) => {
  const tex = useMemo(() => {
    const c = document.createElement('canvas');
    c.width = 720; c.height = Math.round(720 / aspect);
    const ctx = c.getContext('2d')!;
    ctx.fillStyle = dark ? '#0F172A' : '#FDF6E3';
    ctx.fillRect(0, 0, c.width, c.height);
    ctx.textAlign = 'left';
    let y = 90;
    if (text?.header) {
      ctx.fillStyle = dark ? '#1E293B' : '#EAD9B8';
      ctx.fillRect(0, 0, c.width, 110);
      ctx.fillStyle = dark ? '#F8FAFC' : '#26221C';
      ctx.font = '700 52px Inter, Arial, sans-serif';
      ctx.fillText(text.header, 44, 74);
      y = 200;
    }
    ctx.font = '500 46px Inter, Arial, sans-serif';
    for (const ln of text?.lines ?? []) {
      ctx.fillStyle = dark ? '#E2E8F0' : '#26221C';
      // simple word wrap at ~26 chars
      const words = ln.split(' ');
      let cur = '';
      for (const w of words) {
        if ((cur + ' ' + w).trim().length > 26 && cur) {
          ctx.fillText(cur, 44, y); y += 62; cur = w;
        } else cur = (cur + ' ' + w).trim();
      }
      if (cur) { ctx.fillText(cur, 44, y); y += 78; }
    }
    ctx.font = '900 84px Inter, Arial, sans-serif';
    for (const ln of text?.name ?? []) {
      ctx.fillStyle = dark ? '#FACC15' : '#171410';
      ctx.fillText(ln, 44, y + 30); y += 110;
    }
    const t = new THREE.CanvasTexture(c);
    t.colorSpace = THREE.SRGBColorSpace;
    t.anisotropy = 8;
    return t;
  }, [text?.header, text?.lines?.join('|'), text?.name?.join('|'), dark, aspect]);
  const h = 2.6;
  return (
    <group position={position} rotation={rotation} scale={scale}>
      <mesh castShadow><boxGeometry args={[h * aspect + 0.16, h + 0.16, 0.1]} />
        <meshStandardMaterial color="#0A0A0F" roughness={0.35} metalness={0.3} /></mesh>
      <mesh position={[0, 0, 0.06]}>
        <planeGeometry args={[h * aspect, h]} />
        <meshStandardMaterial map={tex} emissive="#FFFFFF" emissiveMap={tex} emissiveIntensity={0.55} roughness={0.5} /></mesh>
    </group>
  );
};
