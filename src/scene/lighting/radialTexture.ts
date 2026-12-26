import { DataTexture, LinearFilter } from "three";

/** A white square that fades from `alpha` in the middle to nothing at the edge. */
export function radialTexture(alpha: number, power: number) {
  const size = 32;
  const middle = (size - 1) / 2;
  const pixels = new Uint8Array(size * size * 4).fill(255);
  for (let i = 0; i < size * size; i++) {
    const distance = Math.hypot(i % size - middle, Math.floor(i / size) - middle) / middle;
    pixels[4 * i + 3] = Math.round(alpha * Math.max(0, 1 - distance) ** power);
  }
  const texture = new DataTexture(pixels, size, size);
  texture.magFilter = texture.minFilter = LinearFilter;
  texture.needsUpdate = true;
  return texture;
}
