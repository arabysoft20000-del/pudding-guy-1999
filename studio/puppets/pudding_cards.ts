// pudding_cards.ts - static pose cards for the modern cast of "Pudding Guy 1999".
// node make.mjs pudding_cards.ts --out <dir> [-- --mask engineer:idle,toss1 ...]   (default: every pose listed below)
// Each card is 600x930 SVG units with the feet at (300, 900), exported at 1200 px height.
import { sale } from "./out";
import { g, TINTA, f, lineal, radial, trazo, relleno, P } from "./engine";
import { figura, Pose, D, Cara } from "./figure";
import { TODOS } from "./cast";

const W = 600, H = 930, X0 = 300, Y0 = 900, ALTO = 1200, K = ALTO / H;

// ---------------------------------------------------------------- hand props (drawn at the hand, rotated by objAng)
const TF = `font-family="'DejaVu Sans', Arial, sans-serif" font-weight="700"`;
export const pudin = (mano: P, ang: number): string => {
  const A = 0.2 * D;
  return g(
    `<ellipse cx="${0.04 * A}" cy="${0.34 * A}" rx="${0.62 * A}" ry="${0.22 * A}" fill="#2B1526" opacity="0.28"/>` +
    `<path d="M${-0.62 * A} ${-0.62 * A} H${0.62 * A} L${0.42 * A} ${0.55 * A} Q0 ${0.68 * A} ${-0.42 * A} ${0.55 * A} Z" fill="${lineal([-0.6 * A, 0], [0.6 * A, 0], [[0, "#9A5A34"], [0.35, "#C98550"], [0.7, "#8A4A26"], [1, "#5E2E16"]])}" stroke="${TINTA}" stroke-width="${0.09 * A}" stroke-linejoin="round"/>` +
    `<ellipse cx="0" cy="${-0.62 * A}" rx="${0.66 * A}" ry="${0.22 * A}" fill="#F4D27A" stroke="${TINTA}" stroke-width="${0.09 * A}"/>` +
    `<ellipse cx="${-0.14 * A}" cy="${-0.67 * A}" rx="${0.36 * A}" ry="${0.085 * A}" fill="#FFF2C4" opacity="0.9"/>` +
    `<path d="M${-0.52 * A} ${-0.28 * A} H${0.52 * A} L${0.42 * A} ${0.26 * A} Q0 ${0.38 * A} ${-0.42 * A} ${0.26 * A} Z" fill="#F6E7C8" stroke="${TINTA}" stroke-width="${0.06 * A}" stroke-linejoin="round"/>` +
    `<text x="0" y="${0.0 * A}" ${TF} font-size="${0.31 * A}" text-anchor="middle" fill="#6E2E16">PUD</text>` +
    `<text x="0" y="${0.3 * A}" ${TF} font-size="${0.22 * A}" text-anchor="middle" fill="#B5432E">1999</text>` +
    `<path d="M${-0.42 * A} ${-0.38 * A} Q${-0.46 * A} ${-0.05 * A} ${-0.36 * A} ${0.2 * A}" fill="none" stroke="#FFE2B8" stroke-width="${0.09 * A}" stroke-linecap="round" opacity="0.75"/>`,
    `transform="translate(${f(mano[0])} ${f(mano[1])}) rotate(${f(ang)}) scale(0.95)"`);
};
export const caja = (mano: P, ang: number): string => {
  const A = 0.2 * D;
  return g(
    `<rect x="${-1.25 * A}" y="${-0.72 * A}" width="${2.5 * A}" height="${1.5 * A}" rx="${0.1 * A}" fill="${lineal([0, -0.72 * A], [0, 0.78 * A], [[0, "#E8B45E"], [0.5, "#C98A36"], [1, "#8E5A1E"]])}" stroke="${TINTA}" stroke-width="${0.1 * A}"/>` +
    `<rect x="${-1.05 * A}" y="${-0.5 * A}" width="${2.1 * A}" height="${0.62 * A}" rx="${0.06 * A}" fill="#F7ECD2" stroke="${TINTA}" stroke-width="${0.07 * A}"/>` +
    `<text x="0" y="${-0.22 * A}" ${TF} font-size="${0.32 * A}" text-anchor="middle" fill="#7A3418">PUDDING</text>` +
    `<text x="0" y="${0.05 * A}" ${TF} font-size="${0.24 * A}" text-anchor="middle" fill="#B5432E">x12 CUPS</text>` +
    `<circle cx="${-0.72 * A}" cy="${0.5 * A}" r="${0.16 * A}" fill="#7A4428" stroke="${TINTA}" stroke-width="${0.05 * A}"/><circle cx="${-0.24 * A}" cy="${0.5 * A}" r="${0.16 * A}" fill="#7A4428" stroke="${TINTA}" stroke-width="${0.05 * A}"/><circle cx="${0.24 * A}" cy="${0.5 * A}" r="${0.16 * A}" fill="#7A4428" stroke="${TINTA}" stroke-width="${0.05 * A}"/><circle cx="${0.72 * A}" cy="${0.5 * A}" r="${0.16 * A}" fill="#7A4428" stroke="${TINTA}" stroke-width="${0.05 * A}"/>`,
    `transform="translate(${f(mano[0])} ${f(mano[1])}) rotate(${f(ang)})"`);
};
export const boleto = (etiqueta: string, numero: string) => (mano: P, ang: number): string => {
  const A = 0.2 * D, w = 2.9 * A, h = 1.25 * A;
  return g(
    `<rect x="${-w / 2 + 0.05 * A}" y="${-h / 2 + 0.08 * A}" width="${w}" height="${h}" rx="${0.16 * A}" fill="#2B1526" opacity="0.3"/>` +
    `<rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="${0.16 * A}" fill="${lineal([-w / 2, -h / 2], [w / 2, h / 2], [[0, "#FFE9A0"], [0.45, "#F6C64E"], [1, "#D9932A"]])}" stroke="${TINTA}" stroke-width="${0.1 * A}"/>` +
    `<rect x="${-w / 2 + 0.14 * A}" y="${-h / 2 + 0.14 * A}" width="${w - 0.28 * A}" height="${h - 0.28 * A}" rx="${0.08 * A}" fill="none" stroke="#8E5A1E" stroke-width="${0.045 * A}" stroke-dasharray="${0.12 * A} ${0.08 * A}"/>` +
    `<path d="M${-w / 2 + 0.3 * A} ${-h / 2 + 0.4 * A} L${-w / 2 + 0.7 * A} ${-h / 2 + 0.42 * A} L${-w / 2 + 0.55 * A} ${-h / 2 + 0.72 * A} Z" fill="#FFF6D0" stroke="#6E3E0C" stroke-width="${0.045 * A}" stroke-linejoin="round"/>` +
    `<text x="${0.1 * A}" y="${-0.06 * A}" ${TF} font-size="${0.52 * A}" text-anchor="middle" fill="#5A2E0A">${numero}</text>` +
    `<text x="${0.1 * A}" y="${0.38 * A}" ${TF} font-size="${0.27 * A}" text-anchor="middle" fill="#7A4210">${etiqueta}</text>`,
    `transform="translate(${f(mano[0])} ${f(mano[1])}) rotate(${f(ang)})"`);
};
export const recibo = (linea1: string, linea2: string, linea3: string) => (mano: P, ang: number): string => {
  const A = 0.2 * D, w = 1.5 * A, h = 3.0 * A;
  return g(
    `<path d="M${-w / 2} ${-h / 2 + 0.25 * A} L${-w / 2 + 0.2 * A} ${-h / 2} L${-w / 2 + 0.4 * A} ${-h / 2 + 0.22 * A} L${-w / 2 + 0.6 * A} ${-h / 2} L${-w / 2 + 0.8 * A} ${-h / 2 + 0.22 * A} L${-w / 2 + 1.0 * A} ${-h / 2} L${-w / 2 + 1.2 * A} ${-h / 2 + 0.22 * A} L${w / 2} ${-h / 2} V${h / 2} H${-w / 2} Z" fill="#FBF4E2" stroke="${TINTA}" stroke-width="${0.085 * A}" stroke-linejoin="round"/>` +
    `<text x="0" y="${-0.82 * A}" ${TF} font-size="${0.27 * A}" text-anchor="middle" fill="#3A2A24">PUDDING MART</text>` +
    `<path d="M${-0.55 * A} ${-0.62 * A} H${0.55 * A}" stroke="#8A7A6A" stroke-width="${0.05 * A}" stroke-dasharray="${0.1 * A} ${0.08 * A}"/>` +
    `<text x="0" y="${-0.22 * A}" ${TF} font-size="${0.32 * A}" text-anchor="middle" fill="#B5432E">${linea1}</text>` +
    `<text x="0" y="${0.26 * A}" ${TF} font-size="${0.25 * A}" text-anchor="middle" fill="#3A2A24">${linea2}</text>` +
    `<path d="M${-0.55 * A} ${0.46 * A} H${0.55 * A}" stroke="#8A7A6A" stroke-width="${0.05 * A}" stroke-dasharray="${0.1 * A} ${0.08 * A}"/>` +
    `<text x="0" y="${0.9 * A}" ${TF} font-size="${0.34 * A}" text-anchor="middle" fill="#2E6A4A">${linea3}</text>` +
    `<rect x="${-0.32 * A}" y="${1.12 * A}" width="${0.64 * A}" height="${0.28 * A}" fill="#3A2A24" opacity="0.8"/>`,
    `transform="translate(${f(mano[0])} ${f(mano[1])}) rotate(${f(ang)})"`);
};
export const tijera = (mano: P, ang: number): string => {
  const A = 0.2 * D;
  return g(
    `<path d="M${-0.1 * A} ${-0.2 * A} L${0.75 * A} ${-0.62 * A} L${0.7 * A} ${-0.44 * A} Z" fill="#E8EEF2" stroke="${TINTA}" stroke-width="${0.07 * A}" stroke-linejoin="round"/>` +
    `<path d="M${-0.1 * A} ${-0.2 * A} L${0.8 * A} ${0.08 * A} L${0.62 * A} ${0.18 * A} Z" fill="#C9D4DC" stroke="${TINTA}" stroke-width="${0.07 * A}" stroke-linejoin="round"/>` +
    `<circle cx="${-0.28 * A}" cy="${-0.3 * A}" r="${0.17 * A}" fill="none" stroke="#E8742E" stroke-width="${0.13 * A}"/>` +
    `<circle cx="${-0.28 * A}" cy="${-0.04 * A}" r="${0.17 * A}" fill="none" stroke="#C4501E" stroke-width="${0.13 * A}"/>` +
    `<circle cx="${-0.08 * A}" cy="${-0.18 * A}" r="${0.08 * A}" fill="#5A6470" stroke="${TINTA}" stroke-width="${0.05 * A}"/>`,
    `transform="translate(${f(mano[0])} ${f(mano[1])}) rotate(${f(ang)})"`);
};
export const barcodeProp = (mano: P, ang: number): string => {
  const A = 0.2 * D;
  return g(
    `<rect x="${-0.7 * A}" y="${-0.42 * A}" width="${1.4 * A}" height="${0.84 * A}" rx="${0.06 * A}" fill="#FBF7EC" stroke="${TINTA}" stroke-width="${0.08 * A}"/>` +
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((i) => `<rect x="${(-0.55 + i * 0.1) * A}" y="${-0.28 * A}" width="${(i % 3 === 0 ? 0.07 : i % 3 === 1 ? 0.04 : 0.055) * A}" height="${0.56 * A}" fill="#1E1A22"/>`).join(""),
    `transform="translate(${f(mano[0])} ${f(mano[1])}) rotate(${f(ang)})"`);
};

// ---------------------------------------------------------------- base and poses
type Poses = Record<string, Pose>;
const STAND = (giro = 16): Pose => ({
  giro, giroCabeza: Math.round(giro * 0.45), dx: 0.04, inclina: -2, cabeza: { rot: 3 },
  cara: { ojos: "luna", boca: "sonrisa", cejas: [2, -7, 0, 0.035] },
  mI: { en: [-0.45, -1.32], codo: 1, delante: true }, mD: { en: [0.47, -1.3], codo: -1, delante: true },
  pI: [-0.15, 0], pD: [0.13, 0],
} as Pose);
const B = (p: Pose, o: Partial<Pose>): Pose => ({ ...p, ...o });
const F = (ojos: Cara["ojos"], boca: Cara["boca"], cejas: [number, number, number?, number?], mira = 0): Cara => ({ ojos, boca, cejas, mira });

const POSES: Poses = {
  idle: {},
  idle2: { giro: 12, giroCabeza: 6, dx: 0.02, inclina: -1, cabeza: { rot: -3, dx: -0.01 }, cara: F("luna", "sonrisa", [5, -4, 0.01, 0.03]), mD: { en: [0.5, -1.26], codo: -1, delante: true }, mI: { en: [-0.42, -1.34], codo: 1, delante: true } },
  idle3: { giro: 20, giroCabeza: 10, dx: 0.06, inclina: -3, cabeza: { rot: 5 }, cara: F("arco", "sonrisa", [-4, -8, 0, 0.04]), mD: { en: [0.42, -1.34], codo: -1, delante: true }, mI: { en: [-0.48, -1.26], codo: 1, delante: true } },
  talk1: { giro: 20, giroCabeza: 12, dx: 0.04, inclina: -2, cabeza: { rot: 4 }, cara: F("luna", "abierta", [-8, -12, 0.03, 0.04]), mD: { en: [0.7, -1.92], codo: -1, delante: true, dedo: -28 }, mI: { en: [-0.42, -1.36], codo: 1, delante: true } },
  talk2: { giro: 12, giroCabeza: 4, dx: 0.02, inclina: 2, cabeza: { rot: -4 }, cara: F("luna", "abierta", [-6, -8, 0.04, 0.04]), mD: { en: [0.42, -1.36], codo: -1, delante: true }, mI: { en: [-0.74, -1.86], codo: 1, delante: true, dedo: 208 } },
  talk3: { giro: 24, giroCabeza: 14, dx: 0.05, inclina: -1, cabeza: { rot: 6 }, cara: F("media", "o", [-10, -8, 0.04, 0.03]), mD: { en: [0.58, -2.06], codo: -1, delante: true, dedo: -52 }, mI: { en: [-0.36, -1.42], codo: 1, delante: true } },
  question: { giro: 8, giroCabeza: 2, dx: 0.02, inclina: 5, cabeza: { rot: -8, dx: -0.02 }, cara: F("luna", "o", [-10, 4, 0.045, 0.0]), mD: { en: [0.14, -2.34], codo: -1, delante: true, dedo: -70 }, mI: { en: [-0.46, -1.36], codo: 1, delante: true } },
  shrug: { giro: 10, giroCabeza: 4, dx: 0.02, inclina: 1, cabeza: { rot: 6 }, cara: F("luna", "abierta", [-12, 10, 0.05, 0.04]), mD: { en: [0.86, -1.72], codo: -1, delante: true, dedo: -12 }, mI: { en: [-0.86, -1.72], codo: 1, delante: true, dedo: 192 } },
  point_r: { giro: 24, giroCabeza: 12, dx: 0.08, inclina: 4, cabeza: { rot: 2 }, cara: F("luna", "abierta", [-8, -10, 0.03, 0.04]), mD: { en: [1.02, -2.02], codo: -1, delante: true, dedo: -6 }, mI: { en: [-0.4, -1.32], codo: 1, delante: true } },
  point_l: { giro: -20, giroCabeza: -10, dx: -0.06, inclina: 4, cabeza: { rot: -3 }, cara: F("luna", "abierta", [-8, -10, 0.03, 0.04]), mI: { en: [-1.02, -2.02], codo: 1, delante: true, dedo: 186 }, mD: { en: [0.4, -1.32], codo: -1, delante: true } },
  point_r2: { giro: 26, giroCabeza: 14, dx: 0.08, inclina: 2, cabeza: { rot: 5 }, cara: F("media", "sonrisa", [-4, -10, 0.02, 0.04]), mD: { en: [0.95, -1.82], codo: -1, delante: true, dedo: 8 }, mI: { en: [-0.4, -1.34], codo: 1, delante: true } },
  hold: { giro: 18, giroCabeza: 8, dx: 0.04, inclina: -4, cabeza: { rot: 4 }, cara: F("luna", "risa", [-8, -8, 0.02, 0.03]), mD: { en: [0.58, -2.12], codo: -1, delante: true }, objeto: pudin, objMano: "D", objAng: -6, mI: { en: [-0.44, -1.34], codo: 1, delante: true } },
  hold_l: { giro: 14, giroCabeza: 6, dx: 0.02, inclina: 2, cabeza: { rot: -4 }, cara: F("luna", "sonrisa", [2, -9, 0.02, 0.03]), mI: { en: [-0.58, -2.12], codo: 1, delante: true }, objeto: pudin, objMano: "I", objAng: 6, mD: { en: [0.46, -1.32], codo: -1, delante: true } },
  toss1: { giro: -12, giroCabeza: 8, dx: -0.03, inclina: 6, cabeza: { rot: 8 }, cara: F("luna", "abierta", [-10, -10, 0.03, 0.03]), mD: { en: [0.7, -2.62], codo: -1, delante: true }, objeto: pudin, objMano: "D", objAng: -18, mI: { en: [-0.62, -1.7], codo: 1, delante: true }, pI: [-0.2, 0], pD: [0.16, 0] },
  toss2: { giro: 22, giroCabeza: 14, dx: 0.08, inclina: 10, cabeza: { rot: 2 }, cara: F("luna", "dientes", [-6, -12, 0.02, 0.04]), mD: { en: [0.98, -1.62], codo: -1, delante: true, dedo: -8 }, mI: { en: [-0.58, -1.3], codo: 1, delante: true }, pI: [-0.2, 0], pD: [0.18, 0] },
  cheer: { giro: 6, giroCabeza: 0, dx: 0.0, inclina: -5, cabeza: { rot: -4 }, cara: F("arco", "risa", [-10, -10, 0.02, 0.02]), mD: { en: [0.64, -2.66], codo: -1, delante: true }, mI: { en: [-0.64, -2.66], codo: 1, delante: true }, pI: [-0.16, 0], pD: [0.14, 0] },
  cheer2: { giro: -8, giroCabeza: -2, dx: -0.02, inclina: -8, cabeza: { rot: 5 }, cara: F("arco", "risa", [-8, -12, 0.02, 0.03]), mD: { en: [0.9, -2.42], codo: -1, delante: true }, mI: { en: [-0.9, -2.42], codo: 1, delante: true }, pI: [-0.2, 0], pD: [0.18, -0.04] },
  hold_ticket: { giro: 16, giroCabeza: 8, dx: 0.04, inclina: -4, cabeza: { rot: 4 }, cara: F("arco", "risa", [-8, -8, 0.02, 0.03]), mD: { en: [0.66, -2.2], codo: -1, delante: true }, objeto: boleto("AIR MILES", "1.25M"), objMano: "D", objAng: -10, mI: { en: [-0.46, -1.34], codo: 1, delante: true } },
  hold_ticket2: { giro: 10, giroCabeza: 4, dx: 0.02, inclina: -2, cabeza: { rot: -3 }, cara: F("arco", "sonrisa", [-6, -10, 0.02, 0.03]), mD: { en: [0.6, -2.3], codo: -1, delante: true }, objeto: boleto("AIR MILES", "1.25M"), objMano: "D", objAng: 8, mI: { en: [-0.44, -1.32], codo: 1, delante: true } },
  count: { giro: 12, giroCabeza: 4, dx: 0.02, inclina: 2, cabeza: { rot: 6, dy: 0.02 }, cara: F("media", "neutra", [6, -4, 0.01, 0.015]), mI: { en: [-0.42, -2.05], codo: 1, delante: true }, objeto: pudin, objMano: "I", objAng: 4, mD: { en: [0.26, -1.86], codo: -1, delante: true, dedo: 160 } },
  count2: { giro: 8, giroCabeza: 2, dx: 0.02, inclina: 4, cabeza: { rot: 10, dy: 0.025 }, cara: F("media", "o", [4, -8, 0.01, 0.02]), mI: { en: [-0.38, -1.98], codo: 1, delante: true }, objeto: pudin, objMano: "I", objAng: 8, mD: { en: [0.34, -1.66], codo: -1, delante: true, dedo: 140 } },
  proud: { giro: 18, giroCabeza: 6, dx: 0.04, inclina: -6, cabeza: { rot: -6, dy: -0.015 }, cara: F("media", "mueca", [12, -6, 0.0, 0.04]), mD: { en: [0.54, -1.42], codo: -1, delante: true }, mI: { en: [-0.54, -1.42], codo: 1, delante: true } },
  proud2: { giro: 14, giroCabeza: 4, dx: 0.03, inclina: -3, cabeza: { rot: 4, dy: 0.01 }, cara: F("luna", "sonrisa", [4, -8, 0.02, 0.03]), mD: { en: [0.52, -1.4], codo: -1, delante: true }, mI: { en: [-0.52, -1.4], codo: 1, delante: true } },
  flat: { giro: 8, giroCabeza: 2, dx: 0.02, inclina: 0, cabeza: { rot: 0 }, cara: F("media", "seria", [4, 2, 0.02, 0.01]), mD: { en: [0.44, -1.28], codo: -1, delante: true }, mI: { en: [-0.44, -1.28], codo: 1, delante: true } },
  flat2: { giro: 10, giroCabeza: 3, dx: 0.03, inclina: 1, cabeza: { rot: -3 }, cara: F("duro", "mueca", [10, -2, 0.0, 0.02]), mD: { en: [0.42, -1.3], codo: -1, delante: true }, mI: { en: [-0.42, -1.3], codo: 1, delante: true } },
  laugh1: { giro: 10, giroCabeza: 2, dx: 0.02, inclina: -9, dobla: -0.03, cabeza: { rot: -8, dy: -0.01 }, cara: F("arco", "risa", [-10, -10, 0.02, 0.02]), mD: { en: [0.18, -1.64], codo: -1, delante: true }, mI: { en: [-0.7, -1.5], codo: 1, delante: true } },
  laugh2: { giro: 6, giroCabeza: -2, dx: 0.0, inclina: -5, dobla: 0.03, cabeza: { rot: 7, dy: 0.025 }, cara: F("arco", "risa", [-8, -12, 0.03, 0.02]), mD: { en: [0.22, -1.78], codo: -1, delante: true }, mI: { en: [-0.62, -1.72], codo: 1, delante: true, dedo: 200 } },
  laugh3: { giro: 12, giroCabeza: 4, dx: 0.03, inclina: -3, dobla: 0.08, cabeza: { rot: 12, dy: 0.04 }, cara: F("cerrado", "risa", [-6, -10, 0.03, 0.03]), mD: { en: [0.2, -1.56], codo: -1, delante: true }, mI: { en: [-0.56, -1.56], codo: 1, delante: true } },
  shock: { giro: -10, giroCabeza: -4, dx: -0.04, inclina: -12, dobla: -0.04, cabeza: { rot: 4, dy: -0.02 }, cara: F("OO", "grito", [-14, -14, 0.045, 0.045]), mD: { en: [0.86, -1.9], codo: -1, delante: true, dedo: -40 }, mI: { en: [-0.86, -1.9], codo: 1, delante: true, dedo: 220 }, pI: [-0.18, 0], pD: [0.2, 0] },
  shock2: { giro: -6, giroCabeza: -2, dx: -0.02, inclina: -8, dobla: -0.02, cabeza: { rot: -4, dy: -0.015 }, cara: F("OO", "o", [-12, -12, 0.04, 0.04]), mD: { en: [0.76, -2.0], codo: -1, delante: true, dedo: -55 }, mI: { en: [-0.76, -2.0], codo: 1, delante: true, dedo: 235 }, pI: [-0.16, 0], pD: [0.18, 0] },
  panic1: { giro: 0, giroCabeza: -4, dx: 0.0, inclina: -5, cabeza: { rot: 5, dy: 0.01 }, cara: F("OO", "grito", [-14, -14, 0.045, 0.045]), mD: { en: [0.56, -2.48], codo: -1, sobreCabeza: true }, mI: { en: [-0.56, -2.48], codo: 1, sobreCabeza: true }, pI: [-0.18, 0], pD: [0.16, 0] },
  panic2: { giro: 12, giroCabeza: 4, dx: 0.04, inclina: 3, dobla: 0.05, cabeza: { rot: -6, dy: 0.025 }, cara: F("OO", "grito", [-12, -14, 0.04, 0.045]), mD: { en: [0.5, -2.32], codo: -1, delante: true }, mI: { en: [-0.5, -2.32], codo: 1, delante: true }, pI: [-0.2, 0], pD: [0.14, 0] },
  panic3: { giro: -10, giroCabeza: -6, dx: -0.04, inclina: -3, dobla: 0.02, cabeza: { rot: 8, dy: 0.01 }, cara: F("OO", "grito", [-14, -12, 0.045, 0.04]), mD: { en: [0.66, -2.36], codo: -1, sobreCabeza: true }, mI: { en: [-0.62, -2.3], codo: 1, sobreCabeza: true }, pI: [-0.14, 0], pD: [0.2, 0] },
  push: { giro: 16, giroCabeza: 8, dx: 0.04, inclina: 12, dobla: 0.04, cabeza: { rot: 2, dy: 0.02 }, cara: F("luna", "dientes", [-4, -10, 0.02, 0.03]), mD: { en: [0.56, -1.72], codo: -1, delante: true }, mI: { en: [-0.56, -1.72], codo: 1, delante: true }, pI: [-0.24, 0], pD: [0.2, 0] },
  push2: { giro: 10, giroCabeza: 4, dx: 0.02, inclina: 16, dobla: 0.06, cabeza: { rot: -3, dy: 0.025 }, cara: F("luna", "abierta", [-6, -8, 0.03, 0.03]), mD: { en: [0.64, -1.86], codo: -1, delante: true }, mI: { en: [-0.64, -1.86], codo: 1, delante: true }, pI: [-0.26, 0], pD: [0.18, 0] },
  handover: { giro: 14, giroCabeza: 6, dx: 0.03, inclina: 5, dobla: 0.02, cara: F("luna", "sonrisa", [-4, -8, 0.03, 0.03]), mD: { en: [0.62, -1.6], codo: -1, delante: true }, objeto: caja, objMano: "D", objAng: -4, mI: { en: [-0.48, -1.56], codo: 1, delante: true }, pI: [-0.16, 0], pD: [0.16, 0] },
  sweep1: { giro: 24, giroCabeza: 12, dx: 0.08, inclina: 8, dobla: 0.04, cara: F("luna", "seria", [-2, -6, 0.02, 0.02]), mD: { en: [0.92, -2.12], codo: -1, delante: true, dedo: -18 }, mI: { en: [-0.44, -1.3], codo: 1, delante: true }, pI: [-0.22, 0], pD: [0.18, 0] },
  sweep2: { giro: -18, giroCabeza: -8, dx: -0.06, inclina: 14, dobla: 0.05, cara: F("luna", "dientes", [-4, -10, 0.02, 0.03]), mD: { en: [-0.52, -1.38], codo: -1, delante: true }, mI: { en: [-0.72, -1.6], codo: 1, delante: true }, pI: [-0.2, 0], pD: [0.2, 0] },
  cut1: { giro: 12, giroCabeza: 4, dx: 0.03, inclina: 6, dobla: 0.03, cabeza: { rot: 4, dy: 0.02 }, cara: F("luna", "sonrisa", [2, -8, 0.02, 0.03]), mD: { en: [0.3, -1.8], codo: -1, delante: true }, objeto: tijera, objMano: "D", objAng: 70, mI: { en: [-0.46, -1.62], codo: 1, delante: true }, pI: [-0.16, 0], pD: [0.14, 0] },
  cut2: { giro: 10, giroCabeza: 3, dx: 0.02, inclina: 8, dobla: 0.04, cabeza: { rot: 7, dy: 0.03 }, cara: F("luna", "sonrisa", [4, -6, 0.02, 0.03]), mD: { en: [0.42, -1.56], codo: -1, delante: true }, objeto: tijera, objMano: "D", objAng: 96, mI: { en: [-0.44, -1.6], codo: 1, delante: true }, pI: [-0.16, 0], pD: [0.14, 0] },
  walk1: { giro: 18, giroCabeza: 8, dx: 0.06, inclina: 4, dobla: 0.02, cabeza: { rot: 3 }, cara: F("luna", "sonrisa", [2, -8, 0.02, 0.035]), mD: { en: [0.62, -1.5], codo: -1, delante: true }, mI: { en: [-0.5, -1.22], codo: 1, delante: true }, pI: [-0.26, 0], pD: [0.26, -0.03] },
  walk2: { giro: 14, giroCabeza: 6, dx: 0.02, inclina: 3, dobla: 0.02, cabeza: { rot: -3 }, cara: F("luna", "sonrisa", [6, -6, 0.02, 0.03]), mD: { en: [0.44, -1.24], codo: -1, delante: true }, mI: { en: [-0.62, -1.52], codo: 1, delante: true }, pI: [-0.18, -0.03], pD: [0.24, 0] },
  wait: { giro: 12, giroCabeza: 6, dx: 0.03, inclina: 0, cabeza: { rot: 2 }, cara: F("media", "seria", [8, -2, 0.02, 0.01]), mD: { en: [0.34, -2.2], codo: -1, delante: true, dedo: -88 }, mI: { en: [-0.5, -1.36], codo: 1, delante: true } },
  hold_receipt: { giro: 16, giroCabeza: 8, dx: 0.04, inclina: 0, cabeza: { rot: 3 }, cara: F("media", "sonrisa", [4, -8, 0.02, 0.02]), mD: { en: [0.62, -1.98], codo: -1, delante: true }, objeto: recibo("TOTAL", "12,000 CUPS", "$3,100.00"), objMano: "D", objAng: -4, mI: { en: [-0.44, -1.32], codo: 1, delante: true } },
  hold_receipt2: { giro: 10, giroCabeza: 4, dx: 0.02, inclina: 3, cabeza: { rot: -4 }, cara: F("media", "o", [10, 2, 0.02, 0.03]), mD: { en: [0.68, -2.1], codo: -1, delante: true }, objeto: recibo("TOTAL", "12,000 CUPS", "$3,100.00"), objMano: "D", objAng: 6, mI: { en: [-0.46, -1.34], codo: 1, delante: true } },
  hold_barcode: { giro: 22, giroCabeza: 12, dx: 0.05, inclina: -2, cabeza: { rot: 5 }, cara: F("luna", "sonrisa", [-6, -10, 0.02, 0.03]), mD: { en: [0.66, -2.08], codo: -1, delante: true }, objeto: barcodeProp, objMano: "D", objAng: -4, mI: { en: [-0.44, -1.34], codo: 1, delante: true } },
};


// which poses are worth drawing for each character
const USE: Record<string, string[]> = {
  engineer: ["idle", "idle2", "idle3", "talk1", "talk2", "talk3", "question", "shrug", "point_r", "point_l", "point_r2", "hold", "hold_l", "toss1", "toss2", "cheer", "cheer2", "hold_ticket", "hold_ticket2", "count", "count2", "proud", "proud2", "flat", "flat2", "shock", "shock2", "panic1", "panic2", "panic3", "push", "push2", "handover", "sweep1", "sweep2", "cut1", "cut2", "walk1", "walk2", "wait", "hold_receipt", "hold_receipt2", "hold_barcode"],
  cashier: ["idle", "idle2", "idle3", "talk1", "talk2", "talk3", "question", "shrug", "shock", "shock2", "flat", "proud", "proud2", "point_r", "point_l", "hold", "hold_l", "count", "count2", "cheer", "cheer2", "laugh1", "flat2", "wait"],
  staff1: ["idle", "idle2", "idle3", "laugh1", "laugh2", "laugh3", "talk1", "talk2", "point_r", "point_l", "shock", "shock2", "proud", "proud2", "wait", "shrug", "hold", "hold_l", "cheer", "cheer2"],
  staff2: ["idle", "idle2", "idle3", "laugh1", "laugh2", "laugh3", "talk1", "talk2", "point_r", "point_l", "shock", "shock2", "proud", "proud2", "wait", "shrug", "hold", "hold_l", "cheer", "cheer2"],
  staff3: ["idle", "idle2", "idle3", "laugh1", "laugh2", "laugh3", "talk1", "talk2", "point_r", "point_l", "shock", "shock2", "proud", "proud2", "wait", "shrug", "hold", "hold_l", "cheer", "cheer2"],
  charity1: ["idle", "idle2", "idle3", "talk1", "talk2", "cut1", "cut2", "handover", "proud", "proud2", "cheer", "cheer2", "point_l", "laugh1", "shock", "wait", "shrug", "hold", "hold_l"],
  charity2: ["idle", "idle2", "idle3", "talk1", "talk2", "cut1", "cut2", "handover", "proud", "proud2", "cheer", "cheer2", "point_l", "laugh1", "shock", "wait", "shrug", "hold", "hold_l"],
};

const POSE2 = POSES as Record<string, Pose>;
const args = process.argv.slice(2);
const mask = process.env.MASK;
const want = process.env.ONLY_CARD;
const onlyChar = want ? want.split(":")[0] : null, onlyPose = want ? want.split(":")[1] : null;
if (mask) { for (const par of mask.split(",")) { const [k, list] = par.split(":"); if (USE[k] && list) USE[k] = list.split("/"); } }
for (const ch of Object.keys(USE)) {
  if (onlyChar && ch !== onlyChar) continue;
  for (const pn of USE[ch]) {
    if (onlyPose && pn !== onlyPose) continue;
    const base = STAND(ch === "engineer" ? 16 : ch === "cashier" ? 14 : ch === "staff2" ? 12 : 16);
    const mod = POSE2[pn] ?? {};
    const pose = B(base, mod);
    // per-character flavour: shorter/taller character leans a little differently
    if (ch === "staff1" || ch === "staff3") { pose.giro = (pose.giro ?? 0) * 0.8; pose.pI = [-0.17, 0]; pose.pD = [0.15, 0]; }
    if (ch === "charity1" || ch === "cashier") { pose.pI = [-0.12, 0]; pose.pD = [0.1, 0]; }
    const d = figura(TODOS[ch], pose);
    sale(`pc_${ch}_${pn}`, Math.round(W * K), ALTO, g(d.svg, `transform="scale(${K}) translate(${X0} ${Y0})"`));
  }
}
