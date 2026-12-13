#!/usr/bin/env node
/**
 * animal-stills.mjs — verification stills for BlockyCat / BlockyDog /
 * BlockyBird (2026-12-13). Bundles once, renders every still in one
 * process on pinned port 3050. Output:
 * out/animal-stills/ (repo-relative).
 */
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import {buildRenderOptions, bundleToDir, renderStillBatch} from './render_lib.mjs';

const OUT = path.join(process.cwd(), 'out', 'animal-stills');
fs.mkdirSync(OUT, {recursive: true});

const cam3q = {camPos: [4.2, 2.2, 6.4], fov: 42};
const stills = [
  // Cat
  {name: 'cat-3q', frame: 20, props: {asset: 'cat', ...cam3q, camLook: [0, 1.1, 0]}},
  {name: 'cat-side', frame: 20, props: {asset: 'cat', camPos: [11, 1.6, 0], camLook: [0, 1.1, 0], fov: 42}},
  {name: 'cat-front', frame: 20, props: {asset: 'cat', camPos: [0, 1.7, 7], camLook: [0, 1.15, 0], fov: 42}},
  {name: 'cat-walk', frame: 8, props: {asset: 'cat', ...cam3q, camLook: [0, 1.1, 0], walk: 1}},
  // Dog
  {name: 'dog-3q', frame: 20, props: {asset: 'dog', camPos: [4.8, 2.4, 7.4], camLook: [0, 1.35, 0.2], fov: 42}},
  {name: 'dog-side', frame: 20, props: {asset: 'dog', camPos: [12.5, 1.8, 0.3], camLook: [0, 1.35, 0.2], fov: 42}},
  {name: 'dog-front', frame: 20, props: {asset: 'dog', camPos: [0, 1.9, 7.5], camLook: [0, 1.4, 0], fov: 42}},
  {name: 'dog-walk', frame: 8, props: {asset: 'dog', camPos: [4.8, 2.4, 7.4], camLook: [0, 1.35, 0.2], fov: 42, walk: 1}},
  // Bird
  {name: 'bird-3q', frame: 20, props: {asset: 'bird', camPos: [3.6, 1.9, 5.6], camLook: [0, 0.95, 0], fov: 42}},
  {name: 'bird-side', frame: 20, props: {asset: 'bird', camPos: [8.5, 1.3, 0], camLook: [0, 0.95, 0], fov: 42}},
  {name: 'bird-front', frame: 20, props: {asset: 'bird', camPos: [0, 1.4, 6], camLook: [0, 0.95, 0], fov: 42}},
  {name: 'bird-hop', frame: 4, props: {asset: 'bird', camPos: [3.6, 1.9, 5.6], camLook: [0, 0.95, 0], fov: 42, walk: 1}},
  {name: 'bird-fly', frame: 11, props: {asset: 'bird', camPos: [3.6, 2.1, 5.6], camLook: [0, 1.1, 0], fov: 42, fly: 1}},
  // Scale lineup with R6 kid
  {name: 'animals-lineup', frame: 20, props: {asset: 'animals', camPos: [0, 3.2, 19], camLook: [0, 2.0, 0], fov: 50}},
  {name: 'animals-lineup-walk', frame: 8, props: {asset: 'animals', camPos: [0, 3.2, 19], camLook: [0, 2.0, 0], fov: 50, walk: 1}},
];

const opts = buildRenderOptions({port: 3050, logLevel: 'error', scale: 1, timeoutMs: 180_000});
const serveUrl = await bundleToDir({outDir: 'out/bundle-animals', entry: 'src/index.ts'});
const items = stills.map((s) => ({
  id: 'AssetCheck',
  frame: s.frame,
  inputProps: s.props,
  output: path.join(OUT, `${s.name}.png`),
  skipIfExists: false,
}));
const {rendered, skipped} = await renderStillBatch({
  serveUrl,
  items,
  opts,
  onDone: (item) => console.log('still ok ->', path.basename(item.output)),
});
console.log(`done: ${rendered} rendered, ${skipped} skipped -> ${OUT}`);
