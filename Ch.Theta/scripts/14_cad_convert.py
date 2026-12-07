"""Script Editor에서 이 파일 전체를 실행하세요. STEP CAD를 USD로 변환하고 결과를 점검합니다.

Day 1 Part 5에서 GUI 변환(Convert Options)과 같은 설정을 코드로 실행합니다.
변환은 비동기로 진행되므로 Console에 "[3/3] 점검" 결과가 나올 때까지 기다립니다.
"""

def main():
    import asyncio
    from pathlib import Path
    import omni.kit.app
    from pxr import Usd, UsdGeom

    ROOT = Path.home() / "NVIDIA-Omniverse-Books---Practice-Part" / "Ch.Theta"
    INPUT = ROOT / "shared/assets/cad/BX200L-C001.stp"
    OUTPUT = ROOT / "outputs/cad_import.usd"     # 원본 USD와 다른 이름으로 저장합니다.
    REFERENCE = ROOT / "shared/assets/cad/BX200L-C001.usd"

    # GUI의 Convert Options와 같은 값입니다 (omni.kit.converter.hoops_core 511.x 기준 키 이름).
    OPTIONS = {
        "upAxis": 2,           # Override Up-Axis: Z-Axis (0=원본 파일 축, 1=Y, 2=Z)
        "iUpAxis": 2,          # upAxis와 같은 값을 함께 넣어야 Z-up이 적용됩니다.
        "dMetersPerUnit": 1.0, # Unit: Meters (0.0이면 원본 단위 유지)
        "instancingStyle": 0,  # Instancing Style: None (0=None, 1=Reference, 2=Instanceable)
        "tessLOD": 2,          # Tessellation: 기본값 (0=매우 낮음 ~ 4=매우 높음)
    }

    if not INPUT.is_file():
        raise RuntimeError(f"CAD 파일이 없습니다: {INPUT}\n"
                           "저장소가 ~/NVIDIA-Omniverse-Books---Practice-Part 에 있는지, "
                           "터미널에서 git pull로 최신 상태를 받았는지 확인하세요.")
    if OUTPUT.exists():
        raise RuntimeError(f"이미 결과가 있습니다. OUTPUT 이름을 바꾸세요: {OUTPUT}")
    OUTPUT.parent.mkdir(exist_ok=True)

    manager = omni.kit.app.get_app().get_extension_manager()
    manager.set_extension_enabled_immediate("omni.kit.converter.cad", True)
    try:
        from omni.kit.converter.hoops_core import get_instance
    except ImportError as error:
        raise RuntimeError("CAD Converter 확장 기능을 불러올 수 없습니다. "
                           "강사가 제공한 BX200L-C001.usd로 실습을 계속합니다.") from error

    def report(path):
        stage = Usd.Stage.Open(str(path))
        root = stage.GetDefaultPrim() or stage.GetPseudoRoot()
        size = UsdGeom.BBoxCache(Usd.TimeCode.Default(), ["default", "render"]) \
            .ComputeWorldBound(root).ComputeAlignedRange().GetSize()
        up = UsdGeom.GetStageUpAxis(stage)
        height = size[2] if up == UsdGeom.Tokens.z else size[1]
        print(f"  file: {path.name}")
        print(f"  upAxis: {up}, metersPerUnit: {UsdGeom.GetStageMetersPerUnit(stage)}")
        print(f"  defaultPrim: {root.GetPath()}, height: {height:.3f} (stage unit)")

    async def convert():
        print("[1/3] 변환 시작:", INPUT.name, "->", OUTPUT)
        # 변환기는 옵션의 키와 값을 모두 문자열로 받습니다 (Dict[str, str]).
        options = {key: str(value) for key, value in OPTIONS.items()}
        try:
            result = await get_instance().create_converter_task(str(INPUT), str(OUTPUT), options)
        except Exception as error:
            print("변환 중 오류:", type(error).__name__, error)
            return
        print("[2/3] 변환 결과:", result)
        if not OUTPUT.is_file():
            print("결과 파일이 만들어지지 않았습니다. Console의 오류를 확인하세요.")
            return
        print("[3/3] 점검 - 새 변환본")
        report(OUTPUT)
        if REFERENCE.is_file():
            print("      비교 - 제공 USD (Z-up, 1 m/unit, 높이 약 2.108 m)")
            report(REFERENCE)

    asyncio.ensure_future(convert())


main()
