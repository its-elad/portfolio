import { NOT_SOLID } from "./AmbientOcclusion.tsx";

/** The soft shadow the whole diorama casts on the page behind it. */
export function GroundShadow() {
  return (
    <mesh position={[-0.05, -0.29, -0.05]} rotation-x={-Math.PI / 2} layers={NOT_SOLID}>
      <planeGeometry args={[7.4, 7.4]} />
      <shaderMaterial
        transparent
        depthWrite={false}
        vertexShader={`varying vec2 coord;
          void main() {
            coord = abs(uv - 0.5) * 7.4;
            gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
          }`}
        fragmentShader={`varying vec2 coord;
          void main() {
            float edge = length(max(coord - vec2(1.75), 0.0));
            float near = 1.0 - smoothstep(0.0, 0.28, edge);
            float far = 1.0 - smoothstep(0.0, 1.5, edge);
            gl_FragColor = vec4(0.075, 0.052, 0.038, 0.24 * near + 0.26 * far * far);
          }`}
      />
    </mesh>
  );
}
