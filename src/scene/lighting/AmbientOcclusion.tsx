import { useFrame, useThree } from "@react-three/fiber";
import { useEffect, useMemo } from "react";
import {
  CustomBlending,
  DepthTexture,
  DstColorFactor,
  Matrix4,
  MeshBasicMaterial,
  NearestFilter,
  ShaderMaterial,
  WebGLRenderTarget,
  ZeroFactor,
} from "three";
import { FullScreenQuad } from "three/addons/postprocessing/Pass.js";
import { isTouch } from "../../lib/device.ts";

/** Glows, haze and shadow-only shapes. They are drawn, but they don't occlude anything. */
export const NOT_SOLID = 1;

const vertexShader = `
varying vec2 vUv;
void main() {
  vUv = uv;
  gl_Position = vec4(position.xy, 0.0, 1.0);
}`;

const occlusionShader = `
varying vec2 vUv;
uniform sampler2D depthMap;
uniform mat4 projection;
uniform mat4 unproject;
uniform vec2 texel;
const float RADIUS = 0.24; // meters

vec3 viewPosition(vec2 at) {
  vec4 point = unproject * vec4(vec3(at, texture2D(depthMap, at).r) * 2.0 - 1.0, 1.0);
  return point.xyz / point.w;
}

/** The slope toward the neighbor on the same surface, so edges keep their own normal. */
vec3 slope(vec3 here, vec2 step) {
  vec3 ahead = viewPosition(vUv + step) - here;
  vec3 behind = here - viewPosition(vUv - step);
  return abs(ahead.z) < abs(behind.z) ? ahead : behind;
}

void main() {
  if (texture2D(depthMap, vUv).r == 1.0) {
    gl_FragColor = vec4(1.0);
    return;
  }
  vec3 here = viewPosition(vUv);
  vec3 normal = normalize(cross(slope(here, vec2(texel.x, 0.0)), slope(here, vec2(0.0, texel.y))));
  vec2 reach = RADIUS * 0.5 * vec2(projection[0][0], projection[1][1]) / -here.z;
  // Sixteen rotations in a 4 x 4 tile, which the blur below averages out.
  vec2 cell = mod(floor(gl_FragCoord.xy), 4.0);
  float turn = mod(cell.x * 4.0 + cell.y * 7.0 + floor(cell.y / 2.0), 16.0) / 16.0 * 6.28318;
  float sum = 0.0;
  for (int i = 0; i < SAMPLES; i++) {
    float share = (float(i) + 0.5) / float(SAMPLES);
    float angle = turn + float(i) * 2.39996;
    vec3 toward = viewPosition(vUv + reach * pow(share, 1.4) * vec2(cos(angle), sin(angle))) - here;
    float distance2 = dot(toward, toward);
    float falloff = max(0.0, 1.0 - distance2 / (RADIUS * RADIUS));
    sum += falloff * max(0.0, dot(toward, normal) - 0.004) / sqrt(distance2 + 0.0001);
  }
  gl_FragColor = vec4(vec3(clamp(1.0 - 1.5 * sum / float(SAMPLES), 0.0, 1.0)), 1.0);
}`;

const compositeShader = `
varying vec2 vUv;
uniform sampler2D depthMap;
uniform sampler2D occlusionMap;
uniform vec2 texel;
void main() {
  float here = texture2D(depthMap, vUv).r;
  float total = 0.0;
  float weights = 0.0001;
  for (int x = -2; x < 2; x++) for (int y = -2; y < 2; y++) {
    vec2 at = vUv + vec2(x, y) * texel;
    float weight = 1.0 - smoothstep(0.0005, 0.002, abs(texture2D(depthMap, at).r - here));
    total += texture2D(occlusionMap, at).r * weight;
    weights += weight;
  }
  float open = weights > 0.5 ? total / weights : 1.0;
  gl_FragColor = vec4(mix(vec3(0.20, 0.13, 0.10), vec3(1.0), open), 1.0);
}`;

/**
 * Draws the scene, then multiplies soft shading into its corners. The scene itself still goes
 * straight to the screen, so the book and monitor keep the exact colors of their HTML pages.
 */
export function AmbientOcclusion() {
  const camera = useThree((state) => state.camera);
  const gl = useThree((state) => state.gl);
  const { width, height } = useThree((state) => state.size);

  const pass = useMemo(() => {
    const depth = new WebGLRenderTarget(1, 1, { depthTexture: new DepthTexture(1, 1) });
    const occlusion = new WebGLRenderTarget(1, 1, {
      depthBuffer: false,
      magFilter: NearestFilter,
      minFilter: NearestFilter,
    });
    const uniforms = {
      depthMap: { value: depth.depthTexture },
      occlusionMap: { value: occlusion.texture },
      projection: { value: new Matrix4() },
      unproject: { value: new Matrix4() },
      texel: { value: [1, 1] },
    };
    const shared = { vertexShader, depthTest: false, depthWrite: false, toneMapped: false };
    // One uniforms object, so both passes always read the same frame.
    const measure = new ShaderMaterial({
      ...shared,
      fragmentShader: occlusionShader,
      defines: { SAMPLES: isTouch() ? 8 : 16 },
    });
    const multiply = new ShaderMaterial({
      ...shared,
      fragmentShader: compositeShader,
      blending: CustomBlending,
      blendSrc: DstColorFactor,
      blendDst: ZeroFactor,
    });
    measure.uniforms = multiply.uniforms = uniforms;
    return {
      depth,
      occlusion,
      uniforms,
      solid: new MeshBasicMaterial({ colorWrite: false }),
      measure: new FullScreenQuad(measure),
      multiply: new FullScreenQuad(multiply),
    };
  }, []);

  useEffect(() => {
    // Full pixel density adds nothing to a blurred layer.
    pass.depth.setSize(width, height);
    pass.occlusion.setSize(width, height);
    pass.uniforms.texel.value = [1 / width, 1 / height];
  }, [pass, width, height]);

  useEffect(() => {
    camera.layers.enable(NOT_SOLID);
    gl.info.autoReset = false; // the debug panel counts every pass of a frame
    return () => {
      camera.layers.disable(NOT_SOLID);
      gl.info.autoReset = true;
    };
  }, [camera, gl]);

  // A priority above 0 takes over drawing from React Three Fiber.
  useFrame(({ scene }) => {
    gl.info.reset();
    // First, because it also redraws the shadow map, which needs the shapes on both layers.
    gl.render(scene, camera);

    pass.uniforms.projection.value.copy(camera.projectionMatrix);
    pass.uniforms.unproject.value.copy(camera.projectionMatrixInverse);
    camera.layers.disable(NOT_SOLID);
    scene.overrideMaterial = pass.solid;
    gl.setRenderTarget(pass.depth);
    gl.render(scene, camera);
    scene.overrideMaterial = null;
    camera.layers.enable(NOT_SOLID);

    gl.setRenderTarget(pass.occlusion);
    pass.measure.render(gl);
    gl.setRenderTarget(null);
    gl.autoClear = false;
    pass.multiply.render(gl);
    gl.autoClear = true;
  }, 1);

  return null;
}
