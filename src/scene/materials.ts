import {
  MeshBasicMaterial,
  MeshStandardMaterial,
  NearestFilter,
  SRGBColorSpace,
  type Texture,
} from "three";
import { makeScreensaver } from "./textures/screensaver.ts";

const painted = {
  M_matte: new MeshStandardMaterial({ roughness: 0.9 }),
  M_gloss: new MeshStandardMaterial({ roughness: 0.35 }),
  M_metal: new MeshStandardMaterial({ roughness: 0.4, metalness: 0.6 }),
  M_leaf: new MeshStandardMaterial({ roughness: 0.8 }),
  M_wood: new MeshStandardMaterial({ roughness: 0.58 }),
  M_plaster: new MeshStandardMaterial({ roughness: 0.95 }),
  M_subfloor: new MeshStandardMaterial({ roughness: 0.98 }),
  M_tatami: new MeshStandardMaterial({ roughness: 1 }),
  M_shoji_paper: new MeshStandardMaterial({
    roughness: 1,
    emissive: "#fff0c6",
  }),
  M_lantern: new MeshStandardMaterial({
    roughness: 1,
    emissive: "#ffc36d",
    emissiveIntensity: 0,
  }),
};

painted.M_shoji_paper.onBeforeCompile = (shader) => {
  shader.vertexShader = `varying float paperZ;\n${shader.vertexShader}`
    .replace("#include <project_vertex>", `paperZ = (modelMatrix * vec4(transformed, 1.0)).z;
      #include <project_vertex>`);
  shader.fragmentShader = `varying float paperZ;\n${shader.fragmentShader}`
    .replace("#include <shadowmap_pars_fragment>", `
      #include <shadowmap_pars_fragment>
      #include <shadowmask_pars_fragment>`)
    .replace("#include <emissivemap_fragment>", `
      #include <emissivemap_fragment>
      // Brightest beside the opening, which is centered on z = 0.2.
      float beside = 1.0 - smoothstep(0.45, 1.05, abs(paperZ - 0.2));
      totalEmissiveRadiance *= diffuseColor.rgb * mix(0.25, 1.0, getShadowMask()) * mix(0.45, 1.0, beside);`);
};

painted.M_lantern.onBeforeCompile = (shader) => {
  shader.fragmentShader = shader.fragmentShader.replace("#include <emissivemap_fragment>", `
    #include <emissivemap_fragment>
    float paperTransmission = smoothstep(0.45, 0.7, diffuseColor.g);
    totalEmissiveRadiance *= diffuseColor.rgb * mix(0.35, 1.0, paperTransmission);
    diffuseColor.rgb *= mix(0.1, 0.84, paperTransmission);`);
};

const screen = new MeshStandardMaterial({
  color: "#484848",
  roughness: 0.7,
  emissive: "#ffffff",
  emissiveIntensity: 1.15,
});

export const bookPaper = new MeshBasicMaterial({ toneMapped: false });

/** Shared materials, by the name each model carries. */
export const materials = {
  ...painted,
  M_screen: screen,
  M_book_paper: bookPaper,
  M_dock: new MeshStandardMaterial({ roughness: 0.75, color: "#33302e" }),
};

// The atlas UVs are swatch coordinates; sample the surface detail in meters instead.
function addSurfaceDetail(material: MeshStandardMaterial, pattern: string) {
  material.customProgramCacheKey = () => pattern;
  material.onBeforeCompile = (shader) => {
    shader.vertexShader = `varying vec3 surfacePosition;\n${shader.vertexShader}`
      .replace("#include <project_vertex>", `surfacePosition = (modelMatrix * vec4(transformed, 1.0)).xyz;
        #include <project_vertex>`);
    shader.fragmentShader = `varying vec3 surfacePosition;\n${shader.fragmentShader}`
      .replace("#include <map_fragment>", `#include <map_fragment>\n${pattern}`);
  };
}

addSurfaceDetail(materials.M_tatami, `
  // Stripes follow each mat's long side: the two outer columns turn a quarter.
  bool turned = surfacePosition.z < 0.7915 && (surfacePosition.x < -0.665 || surfacePosition.x > 1.015);
  vec2 weave = turned ? surfacePosition.zx : surfacePosition.xz;
  vec2 stitch = weave * vec2(91.0, 31.0);
  float row = cos(stitch.y * 6.28318 + 0.17 * sin(weave.x * 22.0));
  float thread = cos((stitch.x + 0.5 * floor(stitch.y)) * 6.28318);
  float variation = fract(sin(floor(stitch.y) * 41.73) * 4375.13) - 0.5;
  vec2 visibility = 1.0 - smoothstep(vec2(0.32), vec2(0.85), fwidth(stitch));
  diffuseColor.rgb *= 1.0 + (row * 0.16 + variation * 0.12) * visibility.y + thread * 0.07 * visibility.x;
`);
addSurfaceDetail(materials.M_plaster, `
  vec3 grain = surfacePosition * 152.0;
  float fleck = sin(grain.x + grain.y) * sin(grain.z - grain.y * 0.72);
  float corner = distance(surfacePosition.xz, vec2(-1.8));
  diffuseColor.rgb *= mix(0.86, 1.0, smoothstep(0.0, 0.23, corner))
      + 0.022 * fleck * (1.0 - smoothstep(0.4, 2.0, length(fwidth(grain))));
`);
addSurfaceDetail(materials.M_subfloor, `
  vec3 grain = surfacePosition * 133.0;
  float coarse = sin(grain.x + grain.y * 0.71) * cos(grain.z - grain.y);
  float fine = cos(grain.x * 2.6 + grain.y * 2.1) * sin(grain.z * 2.3 + grain.y * 1.73);
  diffuseColor.rgb *= 1.0 + coarse * 0.12 + fine * 0.08
      * (1.0 - smoothstep(0.5, 2.4, length(fwidth(grain * 2.6))));
`);
addSurfaceDetail(materials.M_wood, `
  vec3 grain = surfacePosition;
  vec3 n = abs(normalize(cross(dFdx(grain), dFdy(grain))));
  float across = mix(grain.y, grain.z, n.y);
  float along = mix(grain.x, grain.z, n.x);
  float warped = across + 0.016 * sin(along * 4.1 + across * 6.0)
      + 0.006 * sin(along * 10.7 + across * 11.0);
  float band = sin(warped * 43.0) * sin(warped * 93.0 + along * 1.7);
  float pores = sin(warped * 334.0) * sin(warped * 223.0 + along * 7.0);
  diffuseColor.rgb *= 1.0 + 0.034 * band
      + 0.014 * pores * (1.0 - smoothstep(0.7, 2.8, fwidth(warped * 334.0)));
`);

for (const [name, material] of Object.entries(materials)) material.name = name;

/** Created with the first model, when there is a document to draw on. */
export const screensaver = {
  update: (_time: number) => {},
};

export function applyPalette(palette: Texture) {
  if (!screen.map) {
    const { texture, update } = makeScreensaver();
    screensaver.update = update;
    screen.emissiveMap = screen.map = texture;
    screen.needsUpdate = true;
  }
  palette.flipY = false; // glTF images start at the top
  palette.colorSpace = SRGBColorSpace;
  palette.magFilter = palette.minFilter = NearestFilter;
  palette.generateMipmaps = false;
  palette.needsUpdate = true;
  for (const material of Object.values(painted)) {
    material.map = palette;
    material.needsUpdate = true;
  }
}
