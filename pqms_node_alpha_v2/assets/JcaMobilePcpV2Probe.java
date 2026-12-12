import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.charset.StandardCharsets;
import java.security.KeyPair;
import java.security.KeyPairGenerator;
import java.security.MessageDigest;
import java.security.Signature;
import java.security.spec.ECGenParameterSpec;
import java.util.Locale;

/**
 * Cross-Language OpenJDK / Android JCA Verification Probe matching `V12NodeAlphaV2PcpClient.kt`.
 * Generates bit-exact 88-byte Big-Endian `PCP_V2_FRAME` payloads signed with real JCA `Ed25519`
 * (X.509 SPKI DER) or Android Hardware Keystore `SHA256withECDSA` (`secp256r1` DER).
 */
public final class JcaMobilePcpV2Probe {
    private static final String PROTOCOL_ID = "PQMS-PCP-V2-FALCON-SIL-2026";
    private static final String FALCON_SHA = "c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e";
    private static final String LITTLE_SEAL = "bb17ede9f04a7bc9028c16230d5894f632613895a1c02b92281414189d014d9f";
    private static final long Q30_SCALE = 1L << 30;

    private static byte[] hexTo32(String hex) {
        String clean = hex.trim().toLowerCase(Locale.US);
        byte[] out = new byte[32];
        for (int i = 0; i < 32; i++) {
            int hi = Character.digit(clean.charAt(i * 2), 16);
            int lo = Character.digit(clean.charAt(i * 2 + 1), 16);
            out[i] = (byte) ((hi << 4) | lo);
        }
        return out;
    }

    private static String toHex(byte[] data) {
        StringBuilder sb = new StringBuilder(data.length * 2);
        for (byte b : data) {
            sb.append(String.format(Locale.US, "%02x", b & 0xFF));
        }
        return sb.toString();
    }

    private static String sha256Hex(byte[] data) throws Exception {
        return toHex(MessageDigest.getInstance("SHA-256").digest(data));
    }

    private static byte[] packFrame(
            String actionId,
            int stageLevel,
            String actionKind,
            String repoName,
            String specHash,
            String payloadSha,
            double rcfEst,
            double deEst,
            int costTokens
    ) throws Exception {
        int rcfQ30 = (int) Math.rint(Math.max(-1.9, Math.min(1.9, rcfEst)) * Q30_SCALE);
        int deQ30 = (int) Math.rint(Math.max(0.0, Math.min(1.9, deEst)) * Q30_SCALE);
        int repoCrc = Integer.parseInt(sha256Hex(repoName.getBytes(StandardCharsets.UTF_8)).substring(0, 4), 16);
        int actCrc = (int) Long.parseLong(sha256Hex(actionId.getBytes(StandardCharsets.UTF_8)).substring(0, 8), 16);
        int kindLen = actionKind.getBytes(StandardCharsets.UTF_8).length & 0xFF;

        ByteBuffer buf = ByteBuffer.allocate(88).order(ByteOrder.BIG_ENDIAN);
        buf.put("PCP2".getBytes(StandardCharsets.US_ASCII));
        buf.put((byte) (stageLevel & 0xFF));
        buf.put((byte) kindLen);
        buf.putShort((short) (repoCrc & 0xFFFF));
        buf.putInt(actCrc);
        buf.put(hexTo32(specHash));
        buf.put(hexTo32(payloadSha));
        buf.putInt(rcfQ30);
        buf.putInt(deQ30);
        buf.putInt(Math.max(0, costTokens));
        return buf.array();
    }

    public static void main(String[] args) throws Exception {
        String mode = args.length > 0 ? args[0] : "GOLDEN";
        String goldenPayload = "27e60eb151fe98bbc8e27e2126c9433ccfe069c9b3f0073df08a7fca7c87b366";
        if ("GOLDEN".equals(mode)) {
            byte[] g = packFrame(
                "android_pcp_v2_golden_01", 0, "CHAT_QUERY",
                "PQMS-SOVEREIGN-CORE-ANDROID-APP", FALCON_SHA, goldenPayload, 0.9952, 0.005, 11
            );
            System.out.println(sha256Hex(g));
            return;
        }

        int stageLevel = "STAGE3_BLOCK".equals(mode) ? 3 : 0;
        String actionId = "STAGE3_BLOCK".equals(mode) ? "mobile_stage3_push_attempt" : "arm64_edge_tailscale_01";
        byte[] raw = packFrame(
            actionId, stageLevel, "PEER_VERIFY",
            "PQMS-SOVEREIGN-CORE-ANDROID-APP", FALCON_SHA, goldenPayload, 0.9952, 0.005, 0
        );
        String sigAlg;
        KeyPair kp;
        if ("ECDSA_P256".equals(mode)) {
            KeyPairGenerator kpg = KeyPairGenerator.getInstance("EC");
            kpg.initialize(new ECGenParameterSpec("secp256r1"));
            kp = kpg.generateKeyPair();
            sigAlg = "SHA256withECDSA";
        } else {
            KeyPairGenerator kpg = KeyPairGenerator.getInstance("Ed25519");
            kp = kpg.generateKeyPair();
            sigAlg = "Ed25519";
        }

        Signature signer = Signature.getInstance(sigAlg);
        signer.initSign(kp.getPrivate());
        signer.update(raw);
        byte[] sig = signer.sign();

        Signature verifier = Signature.getInstance(sigAlg);
        verifier.initVerify(kp.getPublic());
        verifier.update(raw);
        boolean ok = verifier.verify(sig);

        String frameHex = toHex(raw);
        String frameSha = sha256Hex(raw);
        String pubHex = toHex(kp.getPublic().getEncoded());
        String sigHex = toHex(sig);

        System.out.println("{"
            + "\"protocolId\":\"" + PROTOCOL_ID + "\","
            + "\"senderNodeId\":\"PQMS-ANDROID-ARM64-EDGE-01\","
            + "\"substrateProfileId\":\"NODE_MOBILE_ARM64_EDGE\","
            + "\"falconClass1Sha256\":\"" + FALCON_SHA + "\","
            + "\"littleVectorSeal\":\"" + LITTLE_SEAL + "\","
            + "\"binaryFrameHex\":\"" + frameHex + "\","
            + "\"binaryFrameSha256\":\"" + frameSha + "\","
            + "\"signatureAlgorithm\":\"" + sigAlg + "\","
            + "\"publicKeyHex\":\"" + pubHex + "\","
            + "\"signatureHex\":\"" + sigHex + "\","
            + "\"localSignatureVerified\":" + ok
            + "}");
    }
}
