import pytest

from settle import nhanes3


def test_positions_come_from_the_input_block_only():
    program = "LENGTH I1P 8 SEQN 7; INPUT SEQN 1-5 SDPPHASE 40 I1P 1918-1923; LABEL I1P = 'x';"
    assert nhanes3.columns_of(program) == {"SEQN": (0, 5), "SDPPHASE": (39, 40), "I1P": (1917, 1923)}


def test_phase_2_is_sealed():
    with pytest.raises(PermissionError):
        nhanes3.load_nhanes3(phase=2)


def test_loader_on_invented_files(tmp_path, monkeypatch):
    monkeypatch.setattr(nhanes3, "FOLDER", tmp_path)
    layout = {"lab": {"SEQN": 5, "SDPPHASE": 1, "SDPSTRA1": 2, "SDPPSU1": 1, "WTPFSD1": 9, "HSAGEIR": 2, "HSSEX": 1,
                      "DMARETHN": 1, "PHPFAST": 5, "GHP": 4, "G1P": 5, "G2P": 5, "I1P": 6, "I2P": 6},
              "adult": {"SEQN": 5, "HAD1": 1, "HAD6": 1, "HAD10": 1}, "exam": {"SEQN": 5, "BMPBMI": 4, "MAPF12R": 1}}
    good = {"SEQN": 1, "SDPPHASE": 1, "SDPSTRA1": 1, "SDPPSU1": 1, "WTPFSD1": 999.5, "HSAGEIR": 50, "HSSEX": 2, "DMARETHN": 1,
            "PHPFAST": 12, "GHP": 5.1, "G1P": 90.1, "G2P": 88888, "I1P": 8.88, "I2P": 888888,
            "HAD1": 2, "HAD6": " ", "HAD10": 2, "BMPBMI": 25.1, "MAPF12R": " "}
    people = [good, {**good, "SEQN": 2, "SDPPHASE": 2}, {**good, "SEQN": 3, "HAD1": 1}, {**good, "SEQN": 4, "GHP": 8888}]
    for name, fields in layout.items():
        start, program = 1, "INPUT"
        for field, width in fields.items():
            program += f" {field} {start}-{start + width - 1}" if width > 1 else f" {field} {start}"
            start += width
        (tmp_path / f"{name}.sas").write_text("FILENAME x LRECL=9; " + program + ";")
        (tmp_path / f"{name}.dat").write_text("\n".join("".join(str(p[f]).rjust(w) for f, w in fields.items()) for p in people))
    line = lambda n: f"{n:<14}11" + "0011" + " " * 22 + "300300"
    (tmp_path / "deaths.dat").write_text("\n".join(line(n) for n in (1, 2, 3, 4)))
    table = nhanes3.load_nhanes3(phase=1)
    assert list(table.index) == [1]
    row = table.loc[1]
    assert row.leave == 75 and row.died_with_diabetes and row.insulin == 8.88 and row.isna()[["glucose_2h", "insulin_2h"]].all()
