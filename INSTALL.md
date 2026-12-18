# Install

Two independent checks. The Python mirror needs only Python 3. The theory needs Isabelle2024.

Official Isabelle2024 install notes: <https://isabelle.in.tum.de/website-Isabelle2024/installation.html>

Isabelle2024 lists about 4 GB of memory and 2 CPU cores for small experiments. This theory is that size.

## Python mirror

Any Python 3. Uses the standard library only (`itertools`, `sys`). No pip install.

From the repository root:

```
python checker.py
```

Expected last line: `ALL PASS 13/13`. Each named check prints `PASS` or `FAIL` above that line. Exit code 0 means every check passed. This mirror is a consistency check. It is not a second proof kernel.

## Isabelle2024 on Linux or WSL

The recorded 6-second run was on WSL. Download `Isabelle2024_linux.tar.gz` from the install page above.

```
tar -xzf Isabelle2024_linux.tar.gz
Isabelle2024/bin/isabelle build -d /path/to/hajek-cautious-countermodel CautiousCountermodel
```

The prover IDE on Linux is `Isabelle2024/Isabelle2024`. Open `CautiousCountermodel.thy` and process the buffer.

## Isabelle2024 on Windows

Download `Isabelle2024.exe` from the same install page. The self-extracting archive unpacks into a directory you choose and starts Isabelle/jEdit the first time.

From a shell where `isabelle` is on `PATH`, in the repository root:

```
isabelle build -d . CautiousCountermodel
```

Or open `CautiousCountermodel.thy` in Isabelle/jEdit and process the buffer.

## Docker image

The install page also documents a Ubuntu 22.04 image:

```
docker pull makarius/isabelle:Isabelle2024
```

Mount this repository into the container and run the same `isabelle build -d <mounted-path> CautiousCountermodel`.

## What a finished run looks like

The theory's last lemma, `nitpick_check`, asks Nitpick for a model and then ends in `oops`. That `oops` is intentional. It is not a failed proof of the lemmas above it.

Those earlier lemmas (`A1`, `A2`, `A3`, `A5`, `G_equation`, `NE_equation`, `T3`, `collapse_fails`, `tracking_absent`, and the admissibility lemmas) are the kernel receipt. Nitpick on `nitpick_check` is a separate, unprompted model search. The theory header says to expect a genuine model.

Stay on Isabelle2024 for a rerun that matches the recorded check. The theory text names that release (status date 2026-12-17).
