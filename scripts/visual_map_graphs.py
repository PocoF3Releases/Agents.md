"""Diagram relationships. MAPS.md owns the longer, editable path descriptions."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Node:
    key: str
    label: str
    paths: tuple[str, ...] = ()


def node(key: str, label: str, *paths: str) -> Node:
    return Node(key, label, paths)


@dataclass(frozen=True)
class Graph:
    columns: tuple[tuple[Node, ...], ...]
    edges: tuple[tuple[str, str, str], ...]
    widths: tuple[int, ...] = ()


GRAPHS = {
    "workhub-hero": Graph(
        (
            (
                node("historical", "Historical source", "~/references_code"),
                node("stock", "Stock HyperOS", "~/miui/out"),
            ),
            (node("live", "Alioth ROM source", "~/synkaeon"),),
            (node("hub", "Workhub checkout", "~/Agents.md"),),
        ),
        (
            ("historical", "live", "trace interfaces"),
            ("stock", "live", "compare artifacts"),
            ("live", "hub", "record findings"),
        ),
    ),
    "knowledge-map": Graph(
        (
            (node("index", "Topic routing", "INDEX.yaml", "scripts/context.py"),),
            (
                node("how", "How it works"),
                node("current", "What is current"),
                node("why", "Why it changed"),
            ),
            (
                node("decisions", "Behavior and decisions", "memory/"),
                node("guides", "Procedures and setup", "operations/ · references/"),
                node("refs", "Selected source", "state/repositories.yaml"),
                node("tests", "Tests and releases", "state/validation.md", "state/releases.md"),
                node("records", "Dated evidence", "evidence/"),
            ),
        ),
        (
            ("index", "how", "find guidance"),
            ("index", "current", "find status"),
            ("index", "why", "find history"),
            ("how", "decisions", "explains"),
            ("how", "guides", "walks through"),
            ("current", "refs", "pins"),
            ("current", "tests", "records"),
            ("why", "records", "supports"),
        ),
        (162, 170, 252),
    ),
    "maintenance-flow": Graph(
        (
            (
                node("topic", "Topic or evidence edits", "memory/ · operations/ · evidence/"),
                node("maps", "Graph and lookup edits", "scripts/visual_map_graphs.py", "MAPS.md"),
            ),
            (
                node("links", "Knowledge validation", "scripts/validate_knowledge.py"),
                node("previews", "Generated previews", ".github/assets/"),
            ),
            (node("check", "Local workhub check", "scripts/check.py"),),
        ),
        (
            ("topic", "links", "check routes"),
            ("maps", "previews", "regenerate"),
            ("links", "check", "runs in"),
            ("previews", "check", "verify sync"),
        ),
        (242, 220, 186),
    ),
    "source-workspaces": Graph(
        (
            (node("tree", "Alioth checkout", "~/synkaeon"),),
            (
                node("product", "Product and board setup", "device/xiaomi/alioth", "device/xiaomi/sm8250-common"),
                node("vendor", "Binaries and firmware", "vendor/xiaomi/alioth", "vendor/xiaomi/sm8250-common"),
                node("kernel", "Drivers and Xiaomi HALs", "kernel/xiaomi/sm8250 · hardware/xiaomi"),
                node("platform", "Android and Qualcomm", "frameworks/ · hardware/qcom-caf/sm8250"),
                node("extras", "Recovery and camera", "bootable/recovery · device/xiaomi/camera", "vendor/xiaomi/camera"),
            ),
            (node("rom", "Alioth ROM build", "lineage_alioth-cp4a-user"),),
        ),
        (
            ("tree", "product", ""),
            ("tree", "vendor", ""),
            ("tree", "kernel", ""),
            ("tree", "platform", ""),
            ("tree", "extras", ""),
            ("product", "rom", "configures"),
            ("vendor", "rom", "packages"),
            ("kernel", "rom", "drives"),
            ("platform", "rom", "builds"),
            ("extras", "rom", "adds modules"),
        ),
        (142, 305, 175),
    ),
    "reference-indexes": Graph(
        (
            (
                node("android", "Android T + Qualcomm", "android-t-qcom/"),
                node("kona", "Kona reference", "LA.UM.8.12.r1-11900-sm8250.0/"),
            ),
            (node("index", "Prepared indexes", "index/ · local .cache/"),),
            (
                node("search", "Locate source", "tools/repoindex workspace"),
                node("read", "Read a bounded range", "tools/repoindex workspace source"),
            ),
        ),
        (
            ("android", "index", "indexes"),
            ("kona", "index", "indexes"),
            ("index", "search", "search hits"),
            ("index", "read", "indexed lines"),
        ),
        (215, 160, 240),
    ),
    "stock-firmware": Graph(
        (
            (node("ota", "Alioth stock OTA", "~/miui/input/"),),
            (
                node("config", "Services, policy and HALs", "out/vendor/{etc,bin/hw}/"),
                node("blobs", "Libraries and firmware", "out/vendor/{lib,lib64,firmware}/"),
                node("apps", "Stock user space", "out/{product,system,system_ext}/"),
                node("boot", "Boot and board data", "out/{boot,vendor_boot,dtbo}/"),
            ),
            (node("evox", "Live EvoX inputs", "~/synkaeon"),),
        ),
        (
            ("ota", "config", ""),
            ("ota", "blobs", "DumprX extracts"),
            ("ota", "apps", ""),
            ("ota", "boot", ""),
            ("config", "evox", "compare policy"),
            ("blobs", "evox", "match ABI"),
            ("apps", "evox", "trace behavior"),
            ("boot", "evox", "check board data"),
        ),
        (153, 250, 152),
    ),
    "recovery-paths": Graph(
        (
            (
                node("native", "Native recovery", "~/synkaeon/bootable/recovery"),
                node("pbrp", "Standalone PBRP", "memory/pbrp-recovery.md"),
            ),
            (
                node("stock", "Manifest baseline"),
                node("enhanced", "Optional local patches", "bootable/recovery/integration/"),
                node("separate", "Separate recovery build"),
            ),
            (
                node("vendorboot", "ROM packaging", "vendor_boot"),
                node("pbrpimage", "PBRP build artifacts"),
            ),
        ),
        (
            ("native", "stock", "builds"),
            ("native", "enhanced", "can apply"),
            ("stock", "vendorboot", "packages"),
            ("enhanced", "vendorboot", "packages"),
            ("pbrp", "separate", "builds"),
            ("separate", "pbrpimage", "produces"),
        ),
        (190, 228, 175),
    ),
    "agent-workflow": Graph(
        (
            (
                node("codex", "Codex", "AGENTS.md"),
                node("claude", "Claude Code", "CLAUDE.md"),
            ),
            (node("shared", "Shared topic routing", "CURRENT_STATE.md · INDEX.yaml"),),
            (
                node("topic", "Technical owner", "memory/ · operations/ · state/"),
                node("resume", "Private resume state", ".codex/tasks/"),
            ),
        ),
        (
            ("codex", "shared", "reads"),
            ("claude", "shared", "loads rules"),
            ("shared", "topic", "routes task"),
            ("shared", "resume", "routes handoff"),
        ),
        (155, 237, 221),
    ),
    "research-workflow": Graph(
        (
            (node("stock", "Stock artifact", "~/miui/out"),),
            (node("reference", "Historical implementation", "~/references_code"),),
            (node("live", "Current source owner", "~/synkaeon"),),
        ),
        (
            ("stock", "reference", "trace interface"),
            ("reference", "live", "compare callers"),
        ),
        (178, 222, 193),
    ),
    "validation-flow": Graph(
        (
            (node("source", "Source snapshot", "state/repositories.yaml"),),
            (node("build", "Build artifact", "out/target/product/alioth"),),
            (node("device", "Device evidence", "state/validation.md", "evidence/"),),
            (node("release", "Published build", "state/releases.md"),),
        ),
        (
            ("source", "build", "build"),
            ("build", "device", "test"),
            ("device", "release", "confirm"),
        ),
        (162, 173, 153, 141),
    ),
    "history-map": Graph(
        (
            (node("history", "Milestone timeline", "memory/project-history.md"),),
            (node("decisions", "Retained decisions", "memory/final-investigations.md"),),
            (
                node("evidence", "Dated observations", "evidence/README.md"),
                node("code", "Accepted source", "state/implementation-commits.md"),
            ),
        ),
        (
            ("history", "decisions", "explains why"),
            ("decisions", "evidence", "cites"),
            ("decisions", "code", "tracks"),
        ),
        (189, 236, 249),
    ),
    "device-controls": Graph(
        (
            (
                node("board", "Alioth defaults", "device/xiaomi/alioth"),
                node("parts", "XiaomiParts controls", "device/xiaomi/sm8250-common/", "parts/"),
            ),
            (
                node("overlay", "Product overlays"),
                node("touch", "TouchFeature HAL", "hardware/xiaomi"),
                node("thermal", "Thermal profiles", "vendor/etc/"),
            ),
            (
                node("options", "Settings defaults"),
                node("driver", "FocalTech driver", "kernel/xiaomi/sm8250"),
                node("policy", "Vendor thermal policy"),
            ),
        ),
        (
            ("board", "overlay", "configures"),
            ("overlay", "options", "sets defaults"),
            ("parts", "touch", "sets touch mode"),
            ("parts", "thermal", "selects"),
            ("touch", "driver", "applies mode"),
            ("thermal", "policy", "tunes"),
        ),
        (223, 171, 194),
    ),
    "audio-stack": Graph(
        (
            (
                node("board", "Alioth audio config", "device/xiaomi/alioth", "device/xiaomi/sm8250-common"),
                node("control", "Dolby controller", "hardware/xiaomi/dolby"),
            ),
            (node("framework", "AudioFlinger", "frameworks/av"),),
            (
                node("effects", "Dolby and MiSound effects", "vendor/xiaomi/alioth", "vendor/xiaomi/sm8250-common"),
                node("hal", "Qualcomm Audio HAL", "hardware/qcom-caf/sm8250-xiaomi/audio"),
            ),
        ),
        (
            ("board", "framework", "registers"),
            ("control", "framework", "sets DAP"),
            ("framework", "effects", "loads effects"),
            ("framework", "hal", "routes streams"),
        ),
        (238, 142, 241),
    ),
    "haptics-path": Graph(
        (
            (node("request", "Vibration request", "Vibrator · IVibrator"),),
            (node("service", "Xiaomi AIDL service", "hardware/xiaomi/vibrator/aw8697"),),
            (node("driver", "AW8697 input driver", "kernel/xiaomi/sm8250"),),
        ),
        (
            ("request", "service", "calls AIDL"),
            ("service", "driver", "sends playback"),
        ),
        (205, 232, 184),
    ),
    "camera-packaging": Graph(
        (
            (
                node("device", "Product integration", "device/xiaomi/camera"),
                node("vendor", "Packaged APK and libs", "vendor/xiaomi/camera"),
            ),
            (node("app", "Platform-signed camera", "/system/priv-app/MiuiCamera/"),),
            (node("tests", "Scoped camera tests", "state/validation.md#v-camera"),),
        ),
        (
            ("device", "app", "configures"),
            ("vendor", "app", "supplies APK"),
            ("app", "tests", "verified in"),
        ),
        (208, 224, 208),
    ),
    "display-graphics": Graph(
        (
            (
                node("board", "Alioth refresh policy", "device/xiaomi/alioth", "device/xiaomi/sm8250-common"),
                node("gpu", "GPU userspace", "vendor/xiaomi/sm8250-common"),
            ),
            (
                node("sf", "SurfaceFlinger", "frameworks/native"),
                node("kgsl", "KGSL driver", "kernel/xiaomi/sm8250"),
            ),
            (node("composer", "Composer HAL", "hardware/qcom-caf/", "sm8250/display"),),
            (node("drm", "DRM driver", "kernel/xiaomi/sm8250"),),
        ),
        (
            ("board", "sf", "sets"),
            ("sf", "composer", "calls"),
            ("composer", "drm", "KMS"),
            ("gpu", "kgsl", "submits"),
        ),
        (220, 158, 148, 160),
    ),
    "kernel-platform": Graph(
        (
            (
                node("framework", "Android services", "frameworks/base · frameworks/av"),
                node("board", "Board configuration", "device/xiaomi/alioth", "device/xiaomi/sm8250-common"),
            ),
            (
                node("contracts", "Stable HAL contracts", "hardware/interfaces"),
                node("init", "Startup and SELinux", "device rootdir · sepolicy"),
            ),
            (
                node("services", "Xiaomi HAL services", "hardware/xiaomi"),
                node("kernel", "Redline board drivers", "kernel/xiaomi/sm8250"),
            ),
        ),
        (
            ("framework", "contracts", "calls HAL"),
            ("board", "init", "configures"),
            ("contracts", "services", "implemented by"),
            ("init", "kernel", "sets permissions"),
        ),
        (242, 181, 189),
    ),
    "tooling-map": Graph(
        (
            (node("host", "Windows host", "Codex · Claude Code"),),
            (
                node("wsl", "Ubuntu WSL", "Git · Repo · ripgrep"),
                node("device", "Device tools", "ADB · fastboot"),
            ),
            (
                node("source", "Live edits and builds", "~/synkaeon"),
                node("compare", "Reference inspection", "~/references_code · ~/miui/out"),
                node("artifacts", "Builds and device checks", "~/synkaeon/out"),
            ),
        ),
        (
            ("host", "wsl", "opens source"),
            ("host", "device", "can connect"),
            ("wsl", "source", "works in"),
            ("wsl", "compare", "searches"),
            ("device", "artifacts", "checks build"),
        ),
        (176, 174, 219),
    ),
}
