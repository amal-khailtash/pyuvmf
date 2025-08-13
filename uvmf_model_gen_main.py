from pathlib import Path
import sys
import yaml

from typing import Any, Dict, Iterable, Tuple

from uvmf_model_gen import UVMF, UvmfType


def create_uvmf_model(
    interfaces: Dict[str, Dict[str, Any]] | None = None,
    environments: Dict[str, Dict[str, Any]] | None = None,
    uvmf_extra: Dict[str, Any] | None = None,
) -> "UVMF":
    """
    Build and return a UVMF typed object. You can pass partial structures as plain dicts.
    - interfaces: mapping of interface name -> interface dict
    - environments: mapping of environment name -> environment dict
    - uvmf_extra: any additional keys to merge under top-level 'uvmf'
    """
    payload: Dict[str, Any] = {"uvmf": {}}
    if interfaces is not None:
        payload["uvmf"]["interfaces"] = interfaces
    if environments is not None:
        payload["uvmf"]["environments"] = environments
    if uvmf_extra:
        payload["uvmf"].update(uvmf_extra)
    return UVMF.model_validate(payload)


def make_port(
    name: str, direction: str, width: int = 1, **extra: Any
) -> Dict[str, Any]:
    """
    Helper to create a port dict compatible with UVMF schema.
    - direction: e.g. 'input' | 'output' | 'inout' (schema-dependent)
    """
    port = {"name": name, "dir": direction, "width": width}
    if extra:
        port.update(extra)
    return port


def make_interface(
    name: str,
    clock: str,
    reset: str,
    ports: Iterable[Dict[str, Any]] | None = None,
    **extra: Any,
) -> Tuple[str, Dict[str, Any]]:
    """
    Helper to create an interface entry (name, dict) for the interfaces map.
    Ports are wrapped under {'root': [...]}, matching typical UVMF YAML layout.
    """
    iface: Dict[str, Any] = {"clock": clock, "reset": reset}
    if ports is not None:
        iface["ports"] = {"root": list(ports)}
    if extra:
        iface.update(extra)
    return name, iface


def demo_create_uvmf_model() -> UVMF:
    # Build a couple of simple interfaces
    tx_ports = [
        make_port("valid", "output"),
        make_port("ready", "input"),
        make_port("data", "output", width=32),
    ]
    rx_ports = [
        make_port("valid", "input"),
        make_port("ready", "output"),
        make_port("data", "input", width=32),
    ]

    interfaces = dict(
        [
            make_interface("stream_tx_if", clock="clk", reset="rst_n", ports=tx_ports),
            make_interface("stream_rx_if", clock="clk", reset="rst_n", ports=rx_ports),
        ]
    )

    # Create and validate a minimal UVMF model
    model = create_uvmf_model(interfaces=interfaces)

    # Example: inspect a couple of fields
    print("Interfaces in model:", list((model.uvmf.interfaces or {}).keys()))
    for name, iface in (model.uvmf.interfaces or {}).items():
        print(f"{name}: clock={iface.clock}, reset={iface.reset}")
        if iface.ports:
            for p in iface.ports.root:
                print(f"  {p.dir.value} {p.name}[{p.width}]")
        break  # show just the first interface

    return model


def main(yaml_path: str) -> None:
    path = ROOT / yaml_path
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    if not isinstance(data, dict):
        raise ValueError(f"YAML didn't load to a mapping: {type(data)} from {path}")

    # Validate and parse into typed model (v2)
    model = UVMF.model_validate(data)

    # Basic access
    print("Top-level keys:", list(data.keys()))
    print("Has environments?", bool(model.uvmf.environments))
    print("Interfaces count:", len(model.uvmf.interfaces or {}))

    # Access an interface if present
    interfaces = model.uvmf.interfaces or {}
    for name, iface in interfaces.items():
        print(f"Interface '{name}': clock={iface.clock}, reset={iface.reset}")
        if iface.ports:
            for p in iface.ports.root[:2]:  # print first 2 ports as sample
                print("  port:", p.dir.value, p.name, p.width)
        break

    # Dump back to dict/json if needed
    as_dict = model.model_dump(by_alias=True)
    print("Round-trip dict has keys:", list(as_dict.keys()))


if __name__ == "__main__":
    ROOT = Path(__file__).resolve().parent
    # print(ROOT)

    arg_path = sys.argv[1] if len(sys.argv) > 1 else "uvmf_data.yaml"
    # main(arg_path)

    uvmf = UVMF.model_validate(
        {
            "uvmf": {
                "global": {},
                "interfaces": {},
                "util_components": {},
                "environments": {},
                "benches": {},
            }
        }
    )

    print(uvmf.model_dump())
    print("-" * 80)
    print(yaml.safe_dump(uvmf.model_dump(by_alias=True, exclude_none=True, mode="json"), sort_keys=False))
