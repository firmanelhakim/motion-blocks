import type { V3 } from './kit';

/**
 * Location catalogue. Every location has its stage at the local origin:
 * actors around x ∈ [−6, 6], z ∈ [−3, 4], camera on +Z looking toward −Z.
 * `camera` is a good default establishing shot for a 1080×1920 vertical frame.
 */

export type LocationId =
  // exteriors (one shared town map, see environments/town/TownMap.tsx)
  | 'town_overview'
  | 'street'
  | 'crossroads'
  | 'school_exterior'
  | 'house' // front yard of a hero house → pick with scene.variant
  | 'shop'
  | 'playground'
  | 'beach' // night shore (new, moon_off)
  | 'space' // starfield void (new, black_hole)
  | 'mars' // red desert (new, Mars topic)
  | 'tunnel' // vertical shaft (new, hole-through-Earth topic)
  | 'undersea' // seabed with cable (new, undersea-internet topic)
  | 'dryseabed' // cracked dry seabed with beached boat (new, oceans-dried-up topic)
  | 'ice_street' // icy street with mirror reflection (new, no-friction topic)
  | 'studio' // plain empty studio set for prop close-ups (new, robot / phone)
  | 'treehouse' // backyard treehouse at night
  | 'treehouse_interior' // closed treehouse room, mullioned window
  | 'archive' // filing-cabinet room, flash-cut
  | 'stage' // mic on stage, flash-cut
  | 'party' // LED string + filming phones, flash-cut
  | 'cafeteria'
  | 'alley'
  | 'square' // town square stage (Founders' Day)
  | 'court' // basketball court
  // interiors
  | 'classroom'
  | 'hallway'
  | 'living_room' // scene.variant = which family's home
  | 'kitchen'
  | 'bedroom';

export type HouseVariantId = 'blue' | 'yellow' | 'red' | 'white' | 'green';

export interface LocationInfo {
  exterior: boolean;
  label: string;
  camera: { pos: V3; target: V3; fov: number };
  notes: string;
}

const STD_CAM = { pos: [0, 8, 21] as V3, target: [0, 4.6, -2] as V3, fov: 55 };
const ROOM_CAM = { pos: [0, 8.5, 20] as V3, target: [0, 5, -3] as V3, fov: 58 };

export const LOCATION_INFO: Record<LocationId, LocationInfo> = {
  town_overview: {
    exterior: true,
    label: 'Town (aerial)',
    camera: { pos: [-10, 62, 74], target: [8, 0, -6], fov: 55 },
    notes: 'Establishing aerial shot of the whole town for the "In this town..." hook. No actors needed.',
  },
  street: {
    exterior: true,
    label: 'Main Street',
    camera: STD_CAM,
    notes: 'North sidewalk of Main St in front of the blue house; road toward the camera, crossroads to the right (+X).',
  },
  crossroads: {
    exterior: true,
    label: 'Crossroads',
    camera: { pos: [0, 7, 20], target: [0, 5, -6], fov: 55 },
    notes: 'North crosswalk of Main St × Maple Ave; Maple Ave recedes behind the actors, school on the right.',
  },
  school_exterior: {
    exterior: true,
    label: 'School (outside)',
    camera: { pos: [0, 8, 22], target: [0, 7, -8], fov: 58 },
    notes: 'Schoolyard in front of the entrance steps; flagpole left, bike rack right, bus on the side.',
  },
  house: {
    exterior: true,
    label: 'Hero house (front yard)',
    camera: { pos: [0, 8, 22], target: [0, 6.5, -6], fov: 58 },
    notes: 'Front yard of the house picked by scene.variant (blue, yellow, red, white, green). Front door ≈ z −4.',
  },
  shop: {
    exterior: true,
    label: 'RoMart shop',
    camera: STD_CAM,
    notes: 'Sidewalk in front of the corner shop (storefront ≈ z −4), vending machine on the left.',
  },
  beach: {
    exterior: true,
    label: 'Beach (night shore)',
    camera: { pos: [0, 8, 21], target: [0, 4.5, -3], fov: 58 },
    notes: 'Sand shore with the sea at the back (z < -14). Night: dark sea.',
  },
  space: {
    exterior: true,
    label: 'Space',
    camera: { pos: [0, 8, 21], target: [0, 4.5, -3], fov: 58 },
    notes: 'Starfield void with a dark floor for actors. Use skyColor #000000.',
  },
  mars: {
    exterior: true,
    label: 'Mars',
    camera: { pos: [0, 8, 21], target: [0, 4.5, -3], fov: 58 },
    notes: 'Red desert with rocks and distant mountains. Use skyColor #FDBA74.',
  },
  tunnel: {
    exterior: true,
    label: 'Tunnel shaft',
    camera: { pos: [1, 30, 2], target: [0, -12, -1], fov: 55 },
    notes: 'Vertical shaft of stacked dark blocks; sky disc overhead, glowing core sphere below. Camera MUST sit INSIDE the shaft (x,z within ±8) — the walls are solid, any camera outside sees only the brown outer wall. Default is the look-down opening shot (actor falling centre, core below). Look-up shots (camera low, target y≈30) show the sky disc. Use skyColor #1E293B.',
  },
  undersea: {
    exterior: true,
    label: 'Undersea',
    camera: { pos: [0, 8, 21], target: [0, 4.5, -3], fov: 58 },
    notes: 'Sandy seabed with the black cable snaking across it, seaweed, light rays. Use skyColor #1D6FB8.',
  },
  dryseabed: {
    exterior: true,
    label: 'Dry seabed',
    camera: { pos: [0, 8, 21], target: [0, 4.5, -3], fov: 58 },
    notes: 'Cracked pale earth with a beached wooden boat and a whale skeleton. Use skyColor #FDE68A.',
  },
  ice_street: {
    exterior: true,
    label: 'Ice street',
    camera: { pos: [0, 8, 21], target: [0, 4.5, -3], fov: 58 },
    notes: 'Slippery ice street with a mirror reflection under the road, frozen sidewalks, houses and pines. Use skyColor #BFDBFE.',
  },
  studio: {
    exterior: false,
    label: 'Studio',
    camera: { pos: [0, 7, 20], target: [0, 4.5, -3], fov: 58 },
    notes: 'Plain empty studio set (floor + back wall, no furniture) for prop close-ups. Wall colour follows scene.variant: white = light grey, blue = light blue.',
  },
  playground: {
    exterior: true,
    label: 'Town park',
    camera: { pos: [0, 8, 21], target: [0, 4.5, -3], fov: 58 },
    notes: 'Inside the fenced playground: slide tower, swings, sandbox, seesaw. Gate is behind the camera.',
  },
  classroom: {
    exterior: false,
    label: 'Classroom',
    camera: ROOM_CAM,
    notes: 'Chalkboard (scene.boardText) on the back wall, teacher desk left, student desks on both sides of a center aisle.',
  },
  hallway: {
    exterior: false,
    label: 'School hallway',
    camera: ROOM_CAM,
    notes: 'Lockers along the back wall, ROOM 101 door center, trophy case right, bulletin board left.',
  },
  living_room: {
    exterior: false,
    label: 'Living room',
    camera: ROOM_CAM,
    notes: 'Sofa against the back wall facing camera, TV on the left wall, coffee table at z ≈ −1.4. Palette from scene.variant.',
  },
  kitchen: {
    exterior: false,
    label: 'Kitchen',
    camera: ROOM_CAM,
    notes: 'Counters, sink and stove along the back wall, fridge back-left, dining table right (x ≈ 8). Palette from scene.variant.',
  },
  archive: { exterior: false, label: 'Archive (flash-cut)', camera: { pos: [0, 4.5, 15], target: [0, 3.6, -6], fov: 46 }, notes: 'Cabinet rows + sweeping flashlight.' },
  stage: { exterior: false, label: 'Stage mic (flash-cut)', camera: { pos: [0, 4.2, 14], target: [0, 3.4, 0], fov: 42 }, notes: 'Curtain, mic stand, spotlight.' },
  party: { exterior: true, label: 'Party (flash-cut)', camera: { pos: [0, 4.2, 15], target: [0, 3.2, -2], fov: 46 }, notes: 'LED string, filming phones at edges.' },
  treehouse: {
    exterior: true,
    label: 'Treehouse (backyard, night)',
    camera: { pos: [-6, 4.5, 24], target: [0, 1.5, -2], fov: 50 },
    notes: 'Platform floor y=0, backyard ground y=-9. Front (+Z) open with railing; actors x in [-6,6], z in [-4,3]. Built-in rain skips the interior. Scene flash=true adds a lightning light.',
  },
  treehouse_interior: {
    exterior: false,
    label: 'Treehouse interior (closed, window flash)',
    camera: { pos: [-0.4, 4.15, 9.2], target: [0.2, 2.7, -1], fov: 44 },
    notes: 'Closed room: floor y=0, back wall z=-5.5 with mullioned window hole x[0.4,4] y[2.2,6], side walls x=±7.5, beamed ceiling y=7.4. Flash directional outside window casts window-shaped pool. Reveal still only.',
  },
  cafeteria: { exterior: false, label: 'Cafeteria', camera: { pos: [0, 5, 17], target: [0, 3.2, -2], fov: 44 }, notes: 'Long tables + benches.' },
  alley: { exterior: true, label: 'Alley (night)', camera: { pos: [0, 4.5, 15], target: [0, 3.4, -2], fov: 44 }, notes: 'Brick walls, neon sign, bins, puddles.' },
  square: { exterior: true, label: 'Town square stage', camera: { pos: [0, 5.5, 19], target: [0, 4, -5], fov: 46 }, notes: 'Platform top y=1.37, podium left, projector screen back.' },
  court: { exterior: true, label: 'Basketball court', camera: { pos: [0, 5, 17], target: [0, 3.4, -2], fov: 44 }, notes: 'Hoop back-right.' },
  bedroom: {
    exterior: false,
    label: 'Kid bedroom',
    camera: ROOM_CAM,
    notes: 'Bed back-left (top of mattress y ≈ 2.1), gaming desk back-right, wardrobe on the right wall. Palette from scene.variant.',
  },
};

export const isExterior = (l: LocationId) => LOCATION_INFO[l].exterior;
