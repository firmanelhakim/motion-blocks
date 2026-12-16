import React, { useMemo } from 'react';
import * as THREE from 'three';
import { RoundedBox } from '@react-three/drei';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { HairSystem } from './HairSystem';
import { AnimationMode, ExpressionId, PropId } from '../types/schema';
import { Pose } from '../kit/kit';
import {
  CHARACTER_PRESETS,
  CharacterLook,
  normalizeAccessories,
  resolveColor,
  resolveHairColors,
  resolveSkin,
} from '../characters/look';
import { createJeansTexture, createSleeveTexture, createTopTexture, shade, sleeveColorFor } from '../characters/clothing';
import { FacialHairMesh, HeadAccessory } from '../characters/Accessories';
import { BasketballProp, CakeProp, CrumpledLetter, EnvelopeProp, GiftBoxProp, LetterProp, LetterText, MugProp, PenProp, PhoneProp, SkateboardProp } from './StoryProps';

interface R6CharacterProps {
  /** Full look from the character constructor (see src/characters/look.ts). */
  look?: CharacterLook;
  position: [number, number, number];
  rotationY: number;
  rotationX?: number;
  rotationZ?: number;
  /** Procedural animation (idle/walk/wave/...). Ignored when `pose` is given. */
  anim?: AnimationMode;
  expression: ExpressionId;
  prop?: PropId;
  propText?: LetterText;
  propScale?: number;
  propOffset?: [number, number, number];
  /** A V3 Pose from the kit clip library (clipPose / timelinePose). When
   *  given, it drives every body joint and `anim` is ignored — this is how
   *  the R6 presets use the kit's 43 clips. Face stays on the R6
   *  expression system (`expression` prop). (2026-11-21) */
  pose?: Pose;
  /** Cumulative ground distance + current ground speed: walk/sprint/skate
   * phase is driven by distance so feet never skate over the ground. */
  locoDistance?: number;
  locoSpeed?: number;
}

interface FaceExtras {
  freckles?: boolean;
  blush?: boolean;
  starSticker?: boolean;
  stubble?: string;
}

function createFaceTexture(skinColor: string, expression: ExpressionId, extras: FaceExtras = {}): THREE.CanvasTexture {
  const w = 512;
  const h = 512;
  const canvas = document.createElement('canvas');
  canvas.width = w;
  canvas.height = h;
  const ctx = canvas.getContext('2d')!;

  ctx.fillStyle = skinColor;
  ctx.fillRect(0, 0, w, h);

  const cx = w * 0.5;
  const cy = h * 0.52;

  if (extras.stubble) {
    ctx.fillStyle = extras.stubble;
    ctx.globalAlpha = 0.45;
    let sd = 7;
    const rnd = () => {
      sd = (sd * 16807) % 2147483647;
      return (sd - 1) / 2147483646;
    };
    for (let i = 0; i < 900; i++) {
      const a = rnd() * Math.PI;
      const r = Math.sqrt(rnd());
      const x = cx + Math.cos(a) * r * 190;
      const y = cy + 70 + Math.sin(a) * r * 150;
      if (Math.abs(x - cx) < 70 && y < cy + 110) continue; // keep the mouth clear
      ctx.fillRect(x, y, 3, 3);
    }
    ctx.globalAlpha = 1;
  }
  if (extras.blush) {
    ctx.fillStyle = '#F472B6';
    ctx.globalAlpha = 0.32;
    ctx.beginPath();
    ctx.ellipse(cx - 118, cy + 22, 34, 18, 0, 0, Math.PI * 2);
    ctx.ellipse(cx + 118, cy + 22, 34, 18, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.globalAlpha = 1;
  }
  if (extras.freckles) {
    ctx.fillStyle = '#9A5B34';
    ctx.globalAlpha = 0.7;
    const dots = [[-128, 14], [-110, 26], [-96, 10], [-120, 36], [-90, 30], [128, 14], [110, 26], [96, 10], [120, 36], [90, 30]];
    for (const [dx, dy] of dots) {
      ctx.beginPath();
      ctx.arc(cx + dx, cy + dy, 4.5, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.globalAlpha = 1;
  }

  if (extras.starSticker) {
    // Gold star sticker on her left cheek (viewer right).
    const sx = cx + 102;
    const sy = cy + 20;
    ctx.fillStyle = '#FBBF24';
    ctx.strokeStyle = '#B45309';
    ctx.lineWidth = 5;
    ctx.beginPath();
    for (let i = 0; i < 10; i++) {
      const r = i % 2 === 0 ? 88 : 40;
      const a = -Math.PI / 2 + (i * Math.PI) / 5;
      const x = sx + Math.cos(a) * r;
      const y = sy + Math.sin(a) * r;
      if (i === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    }
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
  }

  ctx.fillStyle = '#141414';
  ctx.strokeStyle = '#141414';
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';

  if (expression === 'sleeping') {
    ctx.lineWidth = 14;
    ctx.beginPath();
    ctx.arc(cx - 72, cy - 22, 30, 0.15 * Math.PI, 0.85 * Math.PI, false);
    ctx.stroke();

    ctx.beginPath();
    ctx.arc(cx + 72, cy - 22, 30, 0.15 * Math.PI, 0.85 * Math.PI, false);
    ctx.stroke();

    ctx.lineWidth = 12;
    ctx.beginPath();
    ctx.moveTo(cx - 28, cy + 52);
    ctx.lineTo(cx + 28, cy + 52);
    ctx.stroke();
  } else if (expression === 'shocked' || expression === 'panic') {
    // Expressive Blocky terror/shock face like ref_1_t25
    ctx.fillStyle = '#FFFFFF';
    ctx.lineWidth = 11;
    ctx.beginPath();
    ctx.ellipse(cx - 70, cy - 34, 34, 46, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.beginPath();
    ctx.ellipse(cx + 70, cy - 34, 34, 46, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    // Constricted pupils
    ctx.fillStyle = '#111111';
    ctx.beginPath();
    ctx.ellipse(cx - 70, cy - 34, 11, 16, 0, 0, Math.PI * 2);
    ctx.ellipse(cx + 70, cy - 34, 11, 16, 0, 0, Math.PI * 2);
    ctx.fill();

    // Raised worried eyebrows
    ctx.lineWidth = 13;
    ctx.beginPath();
    ctx.moveTo(cx - 108, cy - 88);
    ctx.lineTo(cx - 38, cy - 102);
    ctx.moveTo(cx + 108, cy - 88);
    ctx.lineTo(cx + 38, cy - 102);
    ctx.stroke();

    // Tall gasping mouth with white teeth bar like ref_1_t25
    ctx.fillStyle = '#FFFFFF';
    ctx.beginPath();
    ctx.roundRect(cx - 48, cy + 20, 96, 86, 24);
    ctx.fill();
    ctx.lineWidth = 13;
    ctx.stroke();
  } else if (expression === 'sad') {
    // Crying: raised inner brows, wet eyes, tear streaks, frown.
    ctx.lineWidth = 13;
    ctx.beginPath();
    ctx.moveTo(cx - 105, cy - 62);
    ctx.lineTo(cx - 38, cy - 88);
    ctx.moveTo(cx + 105, cy - 62);
    ctx.lineTo(cx + 38, cy - 88);
    ctx.stroke();
    ctx.beginPath();
    ctx.ellipse(cx - 68, cy - 26, 21, 30, 0, 0, Math.PI * 2);
    ctx.ellipse(cx + 68, cy - 26, 21, 30, 0, 0, Math.PI * 2);
    ctx.fill();
    // tear streaks
    ctx.strokeStyle = '#7DD3FC';
    ctx.lineWidth = 13;
    ctx.beginPath();
    ctx.moveTo(cx - 68, cy + 8);
    ctx.lineTo(cx - 74, cy + 66);
    ctx.moveTo(cx + 68, cy + 8);
    ctx.lineTo(cx + 74, cy + 66);
    ctx.stroke();
    ctx.strokeStyle = '#141414';
    ctx.lineWidth = 14;
    ctx.beginPath();
    ctx.arc(cx, cy + 96, 44, 1.18 * Math.PI, 1.82 * Math.PI, false);
    ctx.stroke();
  } else if (expression === 'angry') {
    ctx.lineWidth = 16;
    ctx.beginPath();
    ctx.moveTo(cx - 105, cy - 84);
    ctx.lineTo(cx - 32, cy - 52);
    ctx.moveTo(cx + 105, cy - 84);
    ctx.lineTo(cx + 32, cy - 52);
    ctx.stroke();

    ctx.beginPath();
    ctx.ellipse(cx - 68, cy - 26, 20, 28, 0, 0, Math.PI * 2);
    ctx.ellipse(cx + 68, cy - 26, 20, 28, 0, 0, Math.PI * 2);
    ctx.fill();

    ctx.lineWidth = 15;
    ctx.beginPath();
    ctx.arc(cx, cy + 88, 52, 1.2 * Math.PI, 1.8 * Math.PI, false);
    ctx.stroke();
  } else if (expression === 'cool') {
    // Worried/smirk face with expressive brows like ref_5_t2
    ctx.lineWidth = 13;
    ctx.beginPath();
    ctx.moveTo(cx - 102, cy - 78);
    ctx.lineTo(cx - 40, cy - 92);
    ctx.moveTo(cx + 102, cy - 78);
    ctx.lineTo(cx + 40, cy - 92);
    ctx.stroke();

    ctx.beginPath();
    ctx.ellipse(cx - 66, cy - 32, 20, 28, 0, 0, Math.PI * 2);
    ctx.ellipse(cx + 66, cy - 32, 20, 28, 0, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = '#FFFFFF';
    ctx.lineWidth = 12;
    ctx.beginPath();
    ctx.roundRect(cx - 64, cy + 24, 128, 54, 22);
    ctx.fill();
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(cx - 60, cy + 51);
    ctx.lineTo(cx + 60, cy + 51);
    ctx.stroke();
  } else if (expression === 'grin') {
    // Wide toothy grin like the Bolt Boy reference: arched brows, oval
    // eyes, big white grin with a teeth line.
    ctx.lineWidth = 12;
    ctx.beginPath();
    ctx.arc(cx - 68, cy - 62, 32, 1.2 * Math.PI, 1.8 * Math.PI, false);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cx + 68, cy - 62, 32, 1.2 * Math.PI, 1.8 * Math.PI, false);
    ctx.stroke();

    ctx.beginPath();
    ctx.ellipse(cx - 68, cy - 28, 22, 34, 0, 0, Math.PI * 2);
    ctx.ellipse(cx + 68, cy - 28, 22, 34, 0, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = '#FFFFFF';
    ctx.lineWidth = 13;
    ctx.beginPath();
    ctx.roundRect(cx - 88, cy + 12, 176, 80, 26);
    ctx.fill();
    ctx.stroke();
    ctx.lineWidth = 8;
    ctx.beginPath();
    ctx.moveTo(cx - 80, cy + 52);
    ctx.lineTo(cx + 80, cy + 52);
    ctx.stroke();
  } else if (expression === 'laugh') {
    // Happy curved-eye laugh like ref_5_t20
    ctx.lineWidth = 14;
    ctx.beginPath();
    ctx.arc(cx - 66, cy - 24, 28, 1.1 * Math.PI, 1.9 * Math.PI, false);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cx + 66, cy - 24, 28, 1.1 * Math.PI, 1.9 * Math.PI, false);
    ctx.stroke();

    ctx.fillStyle = '#991B1B';
    ctx.beginPath();
    ctx.arc(cx, cy + 20, 68, 0, Math.PI, false);
    ctx.closePath();
    ctx.fill();
    ctx.lineWidth = 12;
    ctx.stroke();

    ctx.fillStyle = '#FFFFFF';
    ctx.fillRect(cx - 58, cy + 20, 116, 20);
  } else if (expression === 'deadpan') {
    // Tired/unimpressed eyes like ref_3_t2 & ref_4_t2
    ctx.lineWidth = 14;
    ctx.beginPath();
    ctx.moveTo(cx - 100, cy - 42);
    ctx.lineTo(cx - 34, cy - 42);
    ctx.moveTo(cx + 34, cy - 42);
    ctx.lineTo(cx + 100, cy - 42);
    ctx.stroke();

    ctx.beginPath();
    ctx.ellipse(cx - 66, cy - 22, 16, 18, 0, 0, Math.PI * 2);
    ctx.ellipse(cx + 66, cy - 22, 16, 18, 0, 0, Math.PI * 2);
    ctx.fill();

    ctx.beginPath();
    ctx.moveTo(cx - 52, cy + 48);
    ctx.lineTo(cx + 52, cy + 48);
    ctx.stroke();
  } else {
    // Classic warm Blocky smile with eyebrows
    ctx.lineWidth = 12;
    ctx.beginPath();
    ctx.arc(cx - 66, cy - 58, 32, 1.2 * Math.PI, 1.8 * Math.PI, false);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cx + 66, cy - 58, 32, 1.2 * Math.PI, 1.8 * Math.PI, false);
    ctx.stroke();

    ctx.beginPath();
    ctx.ellipse(cx - 66, cy - 30, 17, 27, 0, 0, Math.PI * 2);
    ctx.ellipse(cx + 66, cy - 30, 17, 27, 0, 0, Math.PI * 2);
    ctx.fill();

    ctx.lineWidth = 15;
    ctx.beginPath();
    ctx.arc(cx, cy - 4, 78, 0.22 * Math.PI, 0.78 * Math.PI, false);
    ctx.stroke();
  }

  const tex = new THREE.CanvasTexture(canvas);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

function applyBoxUVs(mesh: THREE.Mesh | null, sx: number, sy: number, sz: number) {
  if (!mesh || !mesh.geometry) return;
  const geo = mesh.geometry;
  if (geo.userData.boxUvApplied) return;
  const pos = geo.attributes.position;
  const norm = geo.attributes.normal;
  const uv = geo.attributes.uv;
  if (!pos || !norm || !uv) return;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i);
    const y = pos.getY(i);
    const z = pos.getZ(i);
    const nx = Math.abs(norm.getX(i));
    const ny = Math.abs(norm.getY(i));
    const nz = Math.abs(norm.getZ(i));
    if (nz >= nx && nz >= ny) {
      uv.setXY(i, x / sx + 0.5, y / sy + 0.5);
    } else if (nx >= ny) {
      uv.setXY(i, z / sz + 0.5, y / sy + 0.5);
    } else {
      uv.setXY(i, x / sx + 0.5, z / sz + 0.5);
    }
  }
  uv.needsUpdate = true;
  geo.userData.boxUvApplied = true;
}

function createWordCounterTexture(prop: PropId): THREE.CanvasTexture | null {
  const configs: Partial<Record<PropId, { label: string; sub?: string; border: string; glow: string; textCol: string }>> = {
    counter_high: { label: '912,450', sub: 'WORDS LEFT', border: '#38BDF8', glow: '#0284C7', textCol: '#F8FAFC' },
    counter_mid: { label: '42,810', sub: 'WORDS LEFT', border: '#4ADE80', glow: '#16A34A', textCol: '#F8FAFC' },
    counter_bully: { label: '614,200', sub: 'WORDS LEFT', border: '#C084FC', glow: '#9333EA', textCol: '#F8FAFC' },
    mouth_tape: { label: '912,450', sub: 'WORDS LEFT', border: '#38BDF8', glow: '#0284C7', textCol: '#F8FAFC' },
    counter_3: { label: '3', sub: 'WORDS LEFT', border: '#F59E0B', glow: '#D97706', textCol: '#FDE047' },
    counter_2: { label: '2', sub: 'WORDS LEFT!', border: '#F97316', glow: '#EA580C', textCol: '#FFEDD5' },
    counter_1: { label: '1', sub: 'WORD LEFT!', border: '#EF4444', glow: '#DC2626', textCol: '#FEE2E2' },
    counter_0: { label: '0', sub: 'SILENT FOREVER', border: '#FACC15', glow: '#EAB308', textCol: '#FEF08A' },
    counter_100: { label: '100', sub: 'WORDS LEFT', border: '#38BDF8', glow: '#0284C7', textCol: '#F8FAFC' },
    counter_99: { label: '99', sub: 'WORDS LEFT', border: '#38BDF8', glow: '#0284C7', textCol: '#F8FAFC' },
    counter_98: { label: '98', sub: 'WORDS LEFT', border: '#4ADE80', glow: '#16A34A', textCol: '#F8FAFC' },
    counter_50: { label: '50', sub: 'WORDS LEFT', border: '#C084FC', glow: '#9333EA', textCol: '#F8FAFC' },
    counter_12: { label: '12', sub: 'WORDS LEFT', border: '#F97316', glow: '#EA580C', textCol: '#FFEDD5' },
  };
  const cfg = configs[prop];
  if (!cfg) return null;

  const w = 512;
  const h = 220;
  const canvas = document.createElement('canvas');
  canvas.width = w;
  canvas.height = h;
  const ctx = canvas.getContext('2d')!;

  ctx.clearRect(0, 0, w, h);

  // Dark rounded hologram pill with glowing border
  ctx.fillStyle = 'rgba(9, 13, 22, 0.90)';
  ctx.strokeStyle = cfg.border;
  ctx.lineWidth = 14;
  ctx.beginPath();
  ctx.roundRect(16, 16, w - 32, h - 32, 48);
  ctx.fill();
  ctx.stroke();

  // Main number
  ctx.fillStyle = cfg.textCol;
  ctx.font = cfg.label.length <= 2 ? '900 112px "Segoe UI", Arial, sans-serif' : '900 84px "Segoe UI", Arial, sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(cfg.label, w / 2, h * 0.44);

  // Subtitle label
  if (cfg.sub) {
    ctx.fillStyle = cfg.border;
    ctx.font = '800 28px "Segoe UI", Arial, sans-serif';
    ctx.fillText(cfg.sub, w / 2, h * 0.80);
  }

  const tex = new THREE.CanvasTexture(canvas);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

/**
 * Smoothly beveled Blocky cylinder head geometry (rounded top and bottom rims).
 */
function buildBeveledHeadGeometry(): THREE.BufferGeometry {
  const pts: THREE.Vector2[] = [];
  const r = 0.62;
  const h = 1.15;
  const bevel = 0.16;
  const halfH = h / 2;

  pts.push(new THREE.Vector2(0, -halfH));
  // Bottom bevel
  for (let i = 0; i <= 8; i++) {
    const a = -Math.PI / 2 + (i / 8) * (Math.PI / 2);
    pts.push(new THREE.Vector2(r - bevel + Math.cos(a) * bevel, -halfH + bevel + Math.sin(a) * bevel));
  }
  // Top bevel
  for (let i = 0; i <= 8; i++) {
    const a = (i / 8) * (Math.PI / 2);
    pts.push(new THREE.Vector2(r - bevel + Math.cos(a) * bevel, halfH - bevel + Math.sin(a) * bevel));
  }
  pts.push(new THREE.Vector2(0, halfH));

  return new THREE.LatheGeometry(pts, 32);
}

// ---------------------------------------------------------------------------
// Body-part building blocks
// ---------------------------------------------------------------------------

const ArmSleeve: React.FC<{
  skin: string;
  sleeves: 'long' | 'short' | 'none';
  color: string;
  texture: THREE.Texture;
}> = ({ skin, sleeves, color, texture }) => {
  const long = sleeves === 'long';
  const cy = long ? -0.37 : 0.16;
  const hh = long ? 1.78 : 0.74;
  const th = long ? 1.68 : 0.66;
  // With sleeves the skin block only reaches a little inside the sleeve, so the
  // shoulder top is covered by clothing instead of showing a skin cap.
  const skinTop = sleeves === 'none' ? 0.5 : cy - hh / 2 + 0.2;
  const skinH = skinTop + (long ? 1.32 : 1.5);
  return (
    <>
      <RoundedBox position={[0, skinTop - skinH / 2, 0]} args={[0.98, skinH, 0.98]} radius={0.08} smoothness={4} castShadow receiveShadow>
        <meshStandardMaterial color={skin} roughness={0.4} />
      </RoundedBox>
      {sleeves !== 'none' && (
        <>
          <RoundedBox position={[0, cy, 0]} args={[1.03, hh, 1.03]} radius={0.07} smoothness={4} castShadow receiveShadow>
            <meshStandardMaterial color={color} roughness={0.48} />
          </RoundedBox>
          <mesh position={[0, cy, 0]} castShadow receiveShadow>
            <boxGeometry args={[1.04, th, 0.94]} />
            <meshStandardMaterial map={texture} roughness={0.48} />
          </mesh>
          <mesh position={[0, cy, 0]} castShadow receiveShadow>
            <boxGeometry args={[0.94, th, 1.04]} />
            <meshStandardMaterial map={texture} roughness={0.48} />
          </mesh>
        </>
      )}
    </>
  );
};

const Leg: React.FC<{
  bottomStyle: 'pants' | 'jeans' | 'shorts' | 'skirt';
  bottomColor: string;
  legColor: string;
  jeansTexture: THREE.Texture | null;
  shoeStyle: 'sneakers' | 'boots' | 'formal';
  shoeColor: string;
  soleColor: string;
  shoeSecondary?: string;
  /** Hip swing (x-rotation) — the shoe counter-rotates at the ankle so the
   *  foot stays flatter on high kicks, same as the kit characters
   *  (-p[0] * 0.45). (2026-11-21) */
  hipX?: number;
}> = ({ bottomStyle, bottomColor, legColor, jeansTexture, shoeStyle, shoeColor, soleColor, shoeSecondary, hipX = 0 }) => {
  const fullPants = bottomStyle === 'pants' || bottomStyle === 'jeans';
  return (
    <>
      <RoundedBox position={[0, -0.84, 0]} args={[1.0, 1.68, 1.0]} radius={0.06} smoothness={4} castShadow receiveShadow>
        <meshStandardMaterial color={fullPants ? bottomColor : legColor} roughness={0.5} />
      </RoundedBox>
      {bottomStyle === 'jeans' && jeansTexture && (
        <>
          <mesh position={[0, -0.84, 0]}>
            <boxGeometry args={[1.005, 1.6, 0.95]} />
            <meshStandardMaterial map={jeansTexture} roughness={0.7} />
          </mesh>
          <mesh position={[0, -0.84, 0]}>
            <boxGeometry args={[0.95, 1.6, 1.005]} />
            <meshStandardMaterial map={jeansTexture} roughness={0.7} />
          </mesh>
        </>
      )}
      {bottomStyle === 'shorts' && (
        <RoundedBox position={[0, -0.38, 0]} args={[1.04, 0.8, 1.04]} radius={0.06} smoothness={4} castShadow receiveShadow>
          <meshStandardMaterial color={bottomColor} roughness={0.55} />
        </RoundedBox>
      )}
      {/* Shoe pivots at the ANKLE (y -1.68), not the hip: the shoe group
          counter-rotates -hipX * 0.45 so the foot stays flatter on high
          kicks instead of pointing with the leg. Boxes re-based +1.68. */}
      <group position={[0, -1.68, 0]} rotation={[-hipX * 0.45, 0, 0]}>
      {shoeSecondary && shoeStyle === 'sneakers' && (
        <RoundedBox position={[0, -0.12, -0.28]} args={[1.02, 0.26, 0.45]} radius={0.05} castShadow>
          <meshStandardMaterial color={shoeSecondary} roughness={0.45} />
        </RoundedBox>
      )}
      {shoeStyle === 'boots' ? (
        <RoundedBox position={[0, 0.04, 0.03]} args={[1.05, 0.6, 1.08]} radius={0.06} castShadow>
          <meshStandardMaterial color={shoeColor} roughness={0.55} />
        </RoundedBox>
      ) : (
        <RoundedBox position={[0, -0.12, 0.02]} args={[1.01, 0.28, 1.04]} radius={0.05} castShadow>
          <meshStandardMaterial
            color={shoeColor}
            roughness={shoeStyle === 'formal' ? 0.18 : 0.45}
            metalness={shoeStyle === 'formal' ? 0.15 : 0}
          />
        </RoundedBox>
      )}
      <RoundedBox position={[0, -0.28, 0.02]} args={[1.02, 0.08, 1.05]} radius={0.02}>
        <meshStandardMaterial color={soleColor} roughness={0.4} />
      </RoundedBox>
      </group>
    </>
  );
};

/** Flared skirt hanging from the hips (attached to the torso, so legs swing under it). */
const Skirt: React.FC<{ color: string }> = ({ color }) => (
  <group position={[0, -1.42, 0]} scale={[1, 1, 0.58]}>
    <mesh rotation={[0, Math.PI / 4, 0]} castShadow receiveShadow>
      <cylinderGeometry args={[1.43, 1.72, 0.92, 4, 1]} />
      <meshStandardMaterial color={color} roughness={0.55} flatShading />
    </mesh>
  </group>
);

export const R6Character: React.FC<R6CharacterProps> = ({
  look: lookProp,
  position,
  rotationY,
  rotationX = 0,
  rotationZ = 0,
  anim = 'idle',
  expression,
  prop = 'none',
  propText,
  propScale = 1,
  propOffset = [0, 0, 0],
  pose,
  locoDistance = 0,
  locoSpeed = 0,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const look = lookProp ?? CHARACTER_PRESETS.kid_boy;

  // ---- resolve the constructor look into concrete colors ----
  const skin = resolveSkin(look.skin);
  const hair = resolveHairColors(look.hair);
  const topStyle = look.top.style;
  const topColor = resolveColor(look.top.color);
  const topSecondary = look.top.secondary
    ? resolveColor(look.top.secondary)
    : topStyle === 'tshirt'
    ? topColor
    : shade(topColor, 0.6);
  const sleeves =
    look.top.sleeves ??
    (topStyle === 'tank' ? 'none' : topStyle === 'tshirt' || topStyle === 'polo' || topStyle === 'dress' ? 'short' : 'long');
  const sleeveColor = sleeveColorFor(topStyle, topColor, topSecondary);
  const bottom =
    topStyle === 'dress' ? { style: 'skirt' as const, color: look.top.color, legs: look.bottom.legs } : look.bottom;
  const bottomColor = resolveColor(bottom.color);
  const legColor = resolveColor(bottom.legs, skin);
  const shoeStyle = look.shoes.style ?? 'sneakers';
  const shoeColor = resolveColor(look.shoes.color);
  const soleColor = resolveColor(look.shoes.sole, shoeStyle === 'sneakers' ? '#F8FAFC' : shade(shoeColor, 0.55));
  const accessories = normalizeAccessories(look.accessories);
  const facialHair = look.facialHair ?? 'none';
  const facialHairColor = resolveColor(look.facialHairColor, hair.color);

  const headGeo = useMemo(() => buildBeveledHeadGeometry(), []);
  const faceTexture = useMemo(
    () =>
      createFaceTexture(skin, expression, {
        freckles: look.freckles,
        blush: look.blush,
        starSticker: look.starSticker,
        stubble: facialHair === 'stubble' || facialHair === 'beard' ? facialHairColor : undefined,
      }),
    [skin, expression, look.freckles, look.blush, look.starSticker, facialHair, facialHairColor]
  );
  const torsoMaterials = useMemo(() => {
    const mk = (face: 'front' | 'back' | 'side') =>
      new THREE.MeshStandardMaterial({ map: createTopTexture(topStyle, topColor, topSecondary, skin, face, look.top.emblem), roughness: 0.5 });
    const side = mk('side');
    // BoxGeometry face order: +x, -x, +y, -y, +z (front), -z (back)
    return [side, side, side, side, mk('front'), mk('back')];
  }, [topStyle, topColor, topSecondary, skin, look.top.emblem]);
  const sleeveTexture = useMemo(
    () => createSleeveTexture(topStyle, topColor, topSecondary),
    [topStyle, topColor, topSecondary]
  );
  const jeansTexture = useMemo(
    () => (bottom.style === 'jeans' ? createJeansTexture(bottomColor) : null),
    [bottom.style, bottomColor]
  );
  const counterTexture = useMemo(() => createWordCounterTexture(prop), [prop]);
  const legProps = {
    bottomStyle: bottom.style,
    bottomColor,
    legColor,
    jeansTexture,
    shoeStyle,
    shoeColor,
    soleColor,
    shoeSecondary: look.shoes.secondary ? resolveColor(look.shoes.secondary) : undefined,
  };

  // Deterministic frame-based procedural joint rotations (30 fps)
  const t = frame / fps;

  let torsoOffsetY = 3.0;
  let torsoOffsetX = 0;
  let torsoRotX = 0;
  let torsoRotY = 0;
  let torsoRotZ = 0;

  let neckRotX = 0;
  let neckRotY = 0;
  let neckRotZ = 0;

  let rShoulderX = 0;
  let rShoulderY = 0;
  let rShoulderZ = 0;
  let lShoulderX = 0;
  let lShoulderY = 0;
  let lShoulderZ = 0;

  let rHipX = 0;
  let rHipY = 0;
  let rHipZ = 0;
  let lHipX = 0;
  let lHipY = 0;
  let lHipZ = 0;

  let liftL = 0;
  let liftR = 0;
  let rootPos: [number, number, number] = [0, 0, 0];
  let rootRot: [number, number, number] = [0, 0, 0];

  if (pose) {
    // Kit V3 Pose drives every joint — same mapping as the kit characters
    // (BoltBoy Arm/Leg): armL/legL drive the -x limb (the R6's right side),
    // armR/legR the +x limb (left side). Rest spread 0.07 outward on the
    // arms, matching the kit. `anim` is ignored when a pose is given.
    torsoOffsetY = 3.0 + pose.y;
    torsoOffsetX = pose.rootPos[0];
    torsoRotX = pose.torso[0];
    torsoRotY = pose.torso[1];
    torsoRotZ = pose.torso[2];
    neckRotX = pose.head[0];
    neckRotY = pose.head[1];
    neckRotZ = pose.head[2];
    rShoulderX = pose.armL[0];
    rShoulderY = pose.armL[1];
    rShoulderZ = -(0.07 + pose.armL[2]);
    lShoulderX = pose.armR[0];
    lShoulderY = pose.armR[1];
    lShoulderZ = 0.07 + pose.armR[2];
    rHipX = pose.legL[0];
    rHipY = pose.legL[1];
    rHipZ = -pose.legL[2];
    lHipX = pose.legR[0];
    lHipY = pose.legR[1];
    lHipZ = pose.legR[2];
    liftL = pose.liftL;
    liftR = pose.liftR;
    rootPos = pose.rootPos;
    rootRot = pose.root;
  } else if (anim === 'idle') {
    const breath = Math.sin(t * 2.5);
    torsoOffsetY = 3.0 + breath * 0.03;
    rShoulderZ = -0.05 - breath * 0.02;
    lShoulderZ = 0.05 + breath * 0.02;
    rShoulderX = Math.sin(t * 1.8) * 0.05;
    lShoulderX = -Math.sin(t * 1.8) * 0.05;
    neckRotY = Math.sin(t * 1.2) * 0.1;
  } else if (anim === 'sleep') {
    const snore = Math.sin(t * 3.0);
    torsoOffsetY = 3.0 + snore * 0.04;
    rShoulderZ = -0.15;
    lShoulderZ = 0.15;
    neckRotX = 0.1 + snore * 0.08;
  } else if (anim === 'walk') {
    // Phase from ground distance: foot travel per half-cycle equals
    // root travel, so stance feet stay planted (no skating).
    const amp = Math.min(0.8, Math.max(0.18, locoSpeed * 0.32));
    const phase = (Math.PI * locoDistance) / (3 * Math.sin(amp));
    const swing = Math.sin(phase);
    torsoOffsetY = 3.0 + Math.abs(Math.cos(phase)) * 0.07;
    rShoulderX = swing * amp;
    lShoulderX = -swing * amp;
    rHipX = -swing * amp;
    lHipX = swing * amp;
    torsoRotY = swing * 0.08;
  } else if (anim === 'sprint') {
    const amp = Math.min(1.25, Math.max(0.45, locoSpeed * 0.34));
    const phase = (Math.PI * locoDistance) / (3 * Math.sin(amp));
    const swing = Math.sin(phase);
    torsoOffsetY = 3.0 + Math.abs(Math.cos(phase)) * 0.16;
    torsoRotX = 0.28;
    rShoulderX = swing * 1.55;
    lShoulderX = -swing * 1.55;
    rShoulderZ = -0.15;
    lShoulderZ = 0.15;
    rHipX = -swing * amp;
    lHipX = swing * amp;
    neckRotX = -0.2;
    neckRotY = Math.sin(phase) * 0.1;
  } else if (anim === 'jump') {
    rShoulderX = -2.85;
    lShoulderX = -2.85;
    rShoulderZ = -0.2;
    lShoulderZ = 0.2;
    rHipX = -0.45;
    lHipX = 0.45;
    neckRotX = -0.15;
  } else if (anim === 'sit') {
    // FIX2 shadow_alive 2026-11-23: seated on the ground, legs straight
    // out in front, torso upright. Hips drop 1.5 (torso centre 3.0 -> 1.5,
    // hip pivot at 0.5) and both hips swing forward -1.5 (legs horizontal,
    // forward = negative hip X, same sign as the walk swing). Arms rest
    // slightly forward toward the knees. Static pose (ignores t).
    torsoOffsetY = 1.85;
    rHipX = -1.12;
    lHipX = -1.12;
    rHipZ = 0.3;
    lHipZ = -0.3;
    rShoulderX = -0.35;
    lShoulderX = -0.35;
    neckRotX = -0.05;
  } else if (anim === 'wave') {
    rShoulderX = -2.75;
    rShoulderZ = -0.25 + Math.sin(t * 12.0) * 0.4;
    lShoulderX = Math.sin(t * 2.0) * 0.08;
    neckRotY = -0.15;
  } else if (anim === 'point') {
    rShoulderX = -1.55 + Math.sin(t * 6.0) * 0.02;
    rShoulderZ = -0.1;
    neckRotY = -0.1;
  } else if (anim === 'panting') {
    const heave = Math.sin(t * 9.0);
    torsoOffsetY = 2.92 + heave * 0.08;
    torsoRotX = 0.35 + heave * 0.06;
    rShoulderX = 0.35;
    lShoulderX = 0.35;
    neckRotX = -0.2 + heave * 0.08;
  } else if (anim === 'knocked') {
    torsoRotY = t * 10.0;
    torsoRotZ = 0.35;
    rShoulderX = -2.2;
    lShoulderX = -2.2;
    rHipX = 0.5;
    lHipX = -0.5;
  } else if (anim === 'hold') {
    // Both arms forward and slightly in, holding a letter/cake two-handed
    // (story pilot). Tiny tremble so a held letter reads alive.
    const tremble = Math.sin(t * 13.0) * 0.012;
    torsoOffsetY = 3.0 + Math.sin(t * 2.5) * 0.02;
    rShoulderX = -0.98 + tremble;
    lShoulderX = -0.98 - tremble;
    rShoulderZ = 0.34;
    lShoulderZ = -0.34;
    neckRotX = 0.06;
  } else if (anim === 'holdCake') {
    // Cake OFFERED toward camera (reveal iteration 9): both arms
    // raised forward and in, sleeves foreshortened, hand-block tips
    // land ≈ torso-local [±0.95,-0.33,1.22] beside the plate; the
    // cake prop's offer rig bridges from there to large palms under
    // the front rim (mount [0,-0.62,1.35], scale 0.92).
    torsoOffsetY = 3.0 + Math.sin(t * 2.5) * 0.02;
    rShoulderX = -0.55;
    lShoulderX = -0.55;
    rShoulderZ = 0.14;
    lShoulderZ = -0.14;
    neckRotX = 0.03;
    neckRotY = -0.08;
  } else if (anim === 'holdPhone') {
    // Right arm forward/up holding a phone; left arm relaxed.
    torsoOffsetY = 3.0 + Math.sin(t * 2.5) * 0.02;
    rShoulderX = -1.15;
    rShoulderZ = 0.18;
    lShoulderX = Math.sin(t * 1.8) * 0.05;
    lShoulderZ = 0.08;
    neckRotX = 0.1;
  } else if (anim === 'crumple') {
    // Both arms pull in and down toward the hoodie pocket, squeezing.
    const squeeze = Math.sin(Math.min(1, t) * Math.PI) * 0.06;
    torsoOffsetY = 3.0;
    torsoRotX = 0.08;
    rShoulderX = -0.72 - squeeze;
    lShoulderX = -0.72 - squeeze;
    rShoulderZ = 0.34;
    lShoulderZ = -0.34;
    neckRotX = 0.14;
  } else if (anim === 'skate') {
    // Feet planted along the board; back foot pushes in a
    // distance-driven cycle, then returns to the board.
    const push = Math.max(0, Math.sin(locoDistance * 1.15));
    torsoOffsetY = 3.02 + Math.sin(locoDistance * 2.3) * 0.03;
    torsoRotY = 0.3;
    torsoRotX = 0.12;
    rShoulderZ = -0.85;
    lShoulderZ = 0.85;
    rShoulderX = -0.25;
    lShoulderX = -0.25;
    rHipX = -0.42; lHipX = 0.42 + push * 0.55;
    rHipZ = 0.05; lHipZ = -0.05 - push * 0.18;
    neckRotY = -0.3;
  } else if (anim === 'hug') {
    torsoOffsetY = 3.0;
    torsoRotX = 0.1;
    rShoulderX = -1.05; lShoulderX = -1.05;
    rShoulderZ = 0.55; lShoulderZ = -0.55;
    neckRotX = 0.08;
  } else if (anim === 'celebrate' || anim === 'dance') {
    const beat = t * 8.0;
    const sway = Math.sin(beat);
    torsoOffsetX = sway * 0.32;
    torsoOffsetY = 3.0 + Math.abs(Math.cos(beat * 2)) * 0.2;
    torsoRotZ = -sway * 0.14;
    torsoRotY = Math.cos(beat) * 0.4;
    rShoulderZ = -0.95 + Math.sin(beat * 2) * 0.55;
    lShoulderZ = 0.95 + Math.cos(beat * 2) * 0.55;
    rShoulderX = -2.2 + sway * 0.5;
    lShoulderX = -2.2 - sway * 0.5;
    rHipZ = sway * 0.25;
    lHipZ = sway * 0.25;
    neckRotY = -sway * 0.3;
  }

  return (
    <group
      position={[position[0] + rootPos[0], position[1] + rootPos[1], position[2] + rootPos[2]]}
      rotation={[rotationX + rootRot[0], rotationY + rootRot[1], rotationZ + rootRot[2]]}
      scale={look.scale ?? 1}
    >
      {/* Optional Creepy Shadow Tendrils under feet (like Shadow Tag ref_4_t2) */}
      {prop === 'creepy_shadow' && (
        <group position={[0, 0.04, 0]}>
          <mesh rotation={[-Math.PI / 2, 0, 0]}>
            <circleGeometry args={[1.45, 24]} />
            <meshBasicMaterial color="#050505" />
          </mesh>
          {[0, 1, 2, 3, 4, 5].map((i) => {
            const ang = (i / 6) * Math.PI * 2 + Math.sin(t * 4 + i) * 0.15;
            return (
              <mesh
                key={i}
                position={[Math.cos(ang) * 1.5, 0.01, Math.sin(ang) * 1.5]}
                rotation={[-Math.PI / 2, 0, -ang]}
              >
                <coneGeometry args={[0.22, 1.3, 4]} />
                <meshBasicMaterial color="#050505" />
              </mesh>
            );
          })}
        </group>
      )}

      {/* Seat bench for the sit pose: hips rest on it, legs hang. */}
      {anim === 'sit' && (
        <group>
          <RoundedBox args={[2.4, 0.28, 1.5]} radius={0.06} smoothness={3}
            position={[0, 0.72, -0.35]} castShadow receiveShadow>
            <meshStandardMaterial color="#8A5A3B" roughness={0.8} />
          </RoundedBox>
          {[-0.95, 0.95].map((lx) => (
            <mesh key={lx} position={[lx, 0.3, -0.35]} castShadow receiveShadow>
              <boxGeometry args={[0.28, 0.6, 1.3]} />
              <meshStandardMaterial color="#6B4226" roughness={0.85} />
            </mesh>
          ))}
        </group>
      )}

      {/* HumanoidRootPart / Torso Pivot */}
      <group
        position={[torsoOffsetX, torsoOffsetY, 0]}
        rotation={[torsoRotX, torsoRotY, torsoRotZ]}
      >
        {/* 1. TORSO (2 x 2 x 1 studs) with textured clothing */}
        <RoundedBox args={[2.0, 2.0, 1.0]} radius={0.08} smoothness={4} castShadow receiveShadow>
          <meshStandardMaterial color={topColor} roughness={0.5} />
        </RoundedBox>
        <mesh castShadow receiveShadow material={torsoMaterials}>
          <boxGeometry args={[1.90, 1.90, 1.01]} />
        </mesh>
        {bottom.style === 'skirt' && <Skirt color={bottomColor} />}

        {/* Two-handed held props (story pilot): mounted on the torso
            front where the 'hold' anim puts the hands (y~2.75, z~1.35 in
            actor space; torso group origin is y=3.0). */}
        {prop === 'letter' && (
          <LetterProp
            position={[propOffset[0], -0.18 + propOffset[1], 1.28 + propOffset[2]]}
            rotation={[0.16, 0, -0.03]}
            scale={propScale}
            gripColor={skin}
            text={propText}
          />
        )}
        {prop === 'letterBall' && (
          <CrumpledLetter
            position={[propOffset[0], -0.55 + propOffset[1], 1.05 + propOffset[2]]}
            scale={propScale}
            gripColor={skin}
          />
        )}
        {prop === 'phone' && (
          <PhoneProp
            position={[-0.85 + propOffset[0], -0.05 + propOffset[1], 1.35 + propOffset[2]]}
            rotation={[-0.12, 0.15, 0.05]}
            scale={propScale}
            gripColor={skin}
          />
        )}
        {prop === 'cake' && <CakeProp position={[0, -0.82, 1.42]} scale={0.74} gripColor={skin} sleeveColor={sleeveColor} />}
        {prop === 'envelope' && (
          <EnvelopeProp position={[propOffset[0], -0.35 + propOffset[1], 1.3 + propOffset[2]]}
            rotation={[0.14, 0, -0.02]} scale={propScale} gripColor={skin} />
        )}
        {prop === 'giftBox' && (
          <GiftBoxProp position={[0, -0.55, 1.3]} rotation={[0.1, 0.15, 0]} scale={propScale} gripColor={skin} />
        )}
        {prop === 'pen' && (
          <PenProp position={[-0.7, -0.25, 1.35]} rotation={[-0.15, 0.1, 0]} scale={0.95 * propScale} gripColor={skin} />
        )}
        {prop === 'mug' && (
          <MugProp position={[0, -0.5, 1.3]} scale={1.15 * propScale} gripColor={skin} />
        )}
        {prop === 'basketball' && (
          <BasketballProp position={[0, -0.45, 1.35]} scale={1.1 * propScale} gripColor={skin} spin />
        )}
        {prop === 'skateboardHeld' && (
          <SkateboardProp position={[0.95, -0.75, 0.75]} rotation={[0.2, 0.3, 1.25]} scale={1.15} />
        )}
        {prop === 'snack' && (
          <group position={[-0.85, -0.3, 1.3]} rotation={[-0.1, 0.15, 0.1]}>
            <mesh castShadow><boxGeometry args={[0.55, 0.8, 0.16]} />
              <meshStandardMaterial color="#22C55E" roughness={0.5} emissive="#22C55E" emissiveIntensity={0.12} /></mesh>
            <mesh position={[0, 0.12, 0.09]}><boxGeometry args={[0.4, 0.3, 0.02]} />
              <meshStandardMaterial color="#FACC15" roughness={0.5} /></mesh>
            <mesh position={[0.02, -0.42, -0.1]} castShadow>
              <boxGeometry args={[0.5, 0.4, 0.18]} />
              <meshStandardMaterial color={skin} roughness={0.5} emissive={skin} emissiveIntensity={0.14} /></mesh>
          </group>
        )}
        {prop === 'cakeReveal' && (
          <CakeProp position={[0, -0.95, 1.35]} scale={0.9} gripColor={skin} sleeveColor={sleeveColor} offer candleBoost />
        )}

        {prop === 'skateboard' && (
          <SkateboardProp position={[0, -2.82, 0.05]} rotation={[0, Math.PI / 2, 0]} scale={1.35} />
        )}
        {/* Backpack prop on back of torso */}
        {prop === 'backpack' && (
          <group position={[0, 0.1, -0.72]}>
            <RoundedBox args={[1.5, 1.6, 0.55]} radius={0.12} smoothness={3} castShadow>
              <meshStandardMaterial color="#EF4444" roughness={0.5} />
            </RoundedBox>
            <RoundedBox position={[0, -0.25, -0.25]} args={[1.1, 0.75, 0.25]} radius={0.08} castShadow>
              <meshStandardMaterial color="#B91C1C" roughness={0.5} />
            </RoundedBox>
          </group>
        )}

        {/* 2. NECK & HEAD */}
        <group position={[0, 1.0, 0]} rotation={[neckRotX, neckRotY, neckRotZ]}>
          <group position={[0, 0.62, 0]}>
            {/* Beveled Blocky Cylinder Head */}
            <mesh geometry={headGeo} castShadow receiveShadow>
              <meshStandardMaterial color={skin} roughness={0.38} />
            </mesh>
            {/* Front Face Decal Wrap (+Z) */}
            <mesh>
              <cylinderGeometry args={[0.626, 0.626, 0.94, 28, 1, true, -Math.PI / 3, (2 * Math.PI) / 3]} />
              <meshStandardMaterial map={faceTexture} roughness={0.38} />
            </mesh>

            <FacialHairMesh type={facialHair} color={facialHairColor} />

            {/* Sculpted Layered Hair System */}
            <HairSystem style={look.hair.style} color={hair.color} highlight={hair.highlight} ombre={hair.ombre} />

            {/* Hats, glasses, headphones, bows... */}
            {accessories.map((acc, i) => (
              <HeadAccessory key={`${acc.type}-${i}`} spec={acc} />
            ))}

            {/* Optional Glowing Halo above Head (like The Three Tokens ref_5) */}
            {(prop === 'halo_gold' || prop === 'halo_red' || prop === 'counter_0') && (
              <mesh position={[0, 0.92, 0]} rotation={[Math.PI / 2, 0, 0]}>
                <torusGeometry args={[0.58, 0.08, 12, 32]} />
                <meshStandardMaterial
                  color={prop === 'halo_red' ? '#EF4444' : '#FDE047'}
                  emissive={prop === 'halo_red' ? '#DC2626' : '#FACC15'}
                  emissiveIntensity={0.85}
                  roughness={0.2}
                />
              </mesh>
            )}

            {/* White X Tape over Mouth at Night (for 'mouth_tape' prop) */}
            {prop === 'mouth_tape' && (
              <group position={[0, -0.18, 0.635]}>
                <mesh rotation={[0, 0, 0.35]}>
                  <boxGeometry args={[0.46, 0.11, 0.02]} />
                  <meshStandardMaterial color="#F8FAFC" roughness={0.6} />
                </mesh>
                <mesh rotation={[0, 0, -0.35]}>
                  <boxGeometry args={[0.46, 0.11, 0.02]} />
                  <meshStandardMaterial color="#F8FAFC" roughness={0.6} />
                </mesh>
              </group>
            )}

            {/* Floating 3D Word Counter Hologram above Head */}
            {counterTexture && (
              <group
                position={[0, 1.38 + Math.sin(t * 4) * 0.04, 0]}
                rotation={[0, -rotationY - torsoRotY - neckRotY, 0]}
                scale={
                  prop === 'counter_2' || prop === 'counter_1'
                    ? [1.22, 1.22, 1.22]
                    : prop === 'counter_3' || prop === 'counter_0'
                    ? [1.12, 1.12, 1.12]
                    : [1.0, 1.0, 1.0]
                }
              >
                <mesh>
                  <planeGeometry args={[1.95, 0.84]} />
                  <meshBasicMaterial map={counterTexture} transparent side={THREE.DoubleSide} />
                </mesh>
              </group>
            )}
          </group>
        </group>

        {/* 3. RIGHT ARM (-1.5 X) with 3D Sleeve + Exposed Skin Hand */}
        <group position={[-1.5, 0.5, 0]} rotation={[rShoulderX, rShoulderY, rShoulderZ]}>
          <ArmSleeve skin={skin} sleeves={sleeves} color={sleeveColor} texture={sleeveTexture} />

          {/* Held Props in Right Hand */}
          {prop === 'bloxy_cola' && (
            <group position={[0, -1.55, 0.45]} rotation={[Math.PI / 2, 0, 0]}>
              <mesh castShadow>
                <cylinderGeometry args={[0.24, 0.24, 0.72, 16]} />
                <meshStandardMaterial color="#92400E" roughness={0.25} metalness={0.3} />
              </mesh>
            </group>
          )}

          {/* Juice cup, held upright in the right hand (earth_stops_5s,
              2026-12-03): short translucent glass + orange juice inside +
              white straw. Upright (no rotation) unlike bloxy_cola, so it
              reads as a cup, not a can. The juice flying out is NOT part of
              this prop — the story keys a separate orange ScienceFx sphere
              ('sphere', color #F97316) flying horizontally from the cup. */}
          {prop === 'juice_cup' && (
            <group position={[0, -1.55, 0.45]}>
              {/* glass */}
              <mesh castShadow>
                <cylinderGeometry args={[0.28, 0.24, 0.72, 16]} />
                <meshStandardMaterial color="#BAE6FD" roughness={0.1} metalness={0} transparent opacity={0.45} />
              </mesh>
              {/* orange juice, lower two-thirds of the glass — deepened
                  2026-12-03: the pale-blue glass washed #F97316 out to milky
                  peach in stills, so the juice is darker + more emissive */}
              <mesh position={[0, -0.08, 0]}>
                <cylinderGeometry args={[0.22, 0.2, 0.45, 16]} />
                <meshStandardMaterial color="#EA580C" roughness={0.3} emissive="#C2410C" emissiveIntensity={0.5} />
              </mesh>
              {/* straw — red, so it reads against white (white was invisible) */}
              <mesh position={[0.12, 0.48, 0]} rotation={[0, 0, -0.3]}>
                <cylinderGeometry args={[0.04, 0.04, 0.5, 8]} />
                <meshStandardMaterial color="#EF4444" roughness={0.4} />
              </mesh>
            </group>
          )}

          {prop === 'hammer' && (
            <group position={[0, -1.45, 0.55]} rotation={[Math.PI / 3, 0, 0]}>
              {/* Wooden handle */}
              <mesh castShadow>
                <cylinderGeometry args={[0.08, 0.10, 1.8, 12]} />
                <meshStandardMaterial color="#78350F" roughness={0.6} />
              </mesh>
              {/* Iron hammer head */}
              <RoundedBox position={[0, 0.85, 0]} args={[0.28, 0.28, 0.85]} radius={0.05} castShadow>
                <meshStandardMaterial color="#334155" metalness={0.7} roughness={0.3} />
              </RoundedBox>
            </group>
          )}

          {prop === 'binoculars' && (
            <group position={[0.45, -1.35, 0.55]} rotation={[Math.PI / 2, 0, 0]}>
              {[-0.22, 0.22].map((bx, i) => (
                <group key={i} position={[bx, 0, 0]}>
                  <mesh castShadow>
                    <cylinderGeometry args={[0.18, 0.14, 0.65, 16]} />
                    <meshStandardMaterial color="#0F172A" roughness={0.4} />
                  </mesh>
                  <mesh position={[0, 0.33, 0]}>
                    <cylinderGeometry args={[0.16, 0.16, 0.04, 16]} />
                    <meshStandardMaterial color="#38BDF8" emissive="#0284C7" emissiveIntensity={0.4} />
                  </mesh>
                </group>
              ))}
            </group>
          )}

          {prop === 'pointer' && (
            <group position={[0, -1.45, 0.6]} rotation={[Math.PI / 3, 0, 0]}>
              <mesh castShadow>
                <cylinderGeometry args={[0.05, 0.08, 2.6, 12]} />
                <meshStandardMaterial color="#FDE047" />
              </mesh>
            </group>
          )}

          {/* FIX2 time_stopped 2026-11-23: draw-pose pointer. The plain
              'pointer' (rotation PI/3) dangles down-left with 'idle' and
              tips up-backward with 'point' (arm raised), so the draw never
              read. This variant is rotated ~160deg about X and centred
              just past the hand, so with the 'point' arm (rShoulderX
              -1.55) the stick sits ~18deg above horizontal, aimed
              up-forward at the face the actor points at, and passes
              through the hand (skin block ends y=-1.5, z within +/-0.49).
              Shorter (2.0) so the butt does not poke out behind the elbow. */}
          {prop === 'pointer_draw' && (
            <group position={[0, -1.9, 0.15]} rotation={[2.8, 0, 0]}>
              <mesh castShadow>
                <cylinderGeometry args={[0.05, 0.08, 2.0, 12]} />
                <meshStandardMaterial color="#FDE047" />
              </mesh>
            </group>
          )}

          {prop === 'pan' && (
            <group position={[0, -1.5, 0.55]} rotation={[Math.PI / 2, 0, 0]}>
              <mesh castShadow>
                <cylinderGeometry args={[0.55, 0.5, 0.16, 20]} />
                <meshStandardMaterial color="#1F2937" metalness={0.6} roughness={0.3} />
              </mesh>
            </group>
          )}

          {/* Wooden shelf plank, held in the right hand (friction_5_seconds
              outro: Mia holds the lone shelf plank). Added 2026-11-23 — the
              PropId existed in schema but no branch rendered it, so the
              plank silently never appeared. */}
          {prop === 'wood_plank' && (
            <group position={[0, -1.45, 0.55]} rotation={[Math.PI / 4, 0, 0.15]}>
              <mesh castShadow>
                <boxGeometry args={[0.6, 2.4, 0.14]} />
                <meshStandardMaterial color="#B45309" roughness={0.7} />
              </mesh>
            </group>
          )}
        </group>

        {/* 4. LEFT ARM (+1.5 X) with 3D Sleeve + Exposed Skin Hand */}
        <group position={[1.5, 0.5, 0]} rotation={[lShoulderX, lShoulderY, lShoulderZ]}>
          <ArmSleeve skin={skin} sleeves={sleeves} color={sleeveColor} texture={sleeveTexture} />
          {/* Red Lie Tokens on Left Arm (like ref_5_t10) */}
          {(prop === 'halo_gold' || prop === 'halo_red') &&
            [-0.45, -0.80, -1.15].map((ty, idx) => (
              <mesh key={idx} position={[0.52, ty, 0.12]} rotation={[0, 0, Math.PI / 2]}>
                <cylinderGeometry args={[0.13, 0.13, 0.06, 16]} />
                <meshStandardMaterial color="#DC2626" roughness={0.3} />
              </mesh>
            ))}
        </group>

        {/* 5. RIGHT LEG (-0.5 X) with Pants + Shoe + White Sole */}
        <group position={[-0.5, -1.0 + liftL, 0]} rotation={[rHipX, rHipY, rHipZ]}>
          <Leg {...legProps} hipX={rHipX} />
        </group>

        {/* 6. LEFT LEG (+0.5 X) with Pants + Shoe + White Sole */}
        <group position={[0.5, -1.0 + liftR, 0]} rotation={[lHipX, lHipY, lHipZ]}>
          <Leg {...legProps} hipX={lHipX} />
        </group>
      </group>
    </group>
  );
};
