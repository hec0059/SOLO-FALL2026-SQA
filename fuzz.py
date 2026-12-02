import random
import string
import tempfile
from pathlib import Path

import scanner
import parser

SEED = 5710
ITERATIONS = 100
rng = random.Random(SEED)


def random_string():
    return "".join(
        rng.choices(
            string.ascii_letters + string.digits + string.punctuation,
            k=rng.randint(0, 256)
        )
    )


def random_value():
    return rng.choice([
        None, True, False, 0, -1, 999999,
        "", " ", "\x00", "测试",
        random_string(), [], {}
    ])


def fuzz_method(name, function, cases):
    successes = 0
    errors = {}

    for args in cases:
        try:
            function(*args)
            successes += 1
        except Exception as error:
            signature = type(error).__name__, str(error)
            if signature not in errors:
                errors[signature] = [0, repr(args)]
            errors[signature][0] += 1

    print(f"\nMETHOD: {name}")
    print(f"Inputs tested: {len(cases)}")
    print(f"Completed without exceptions: {successes}")
    print(f"Exceptions: {len(cases) - successes}")

    for (kind, message), (count, sample) in errors.items():
        print(f"  {kind}: {message}")
        print(f"  Occurrences: {count}")
        print(f"  Reproducing input: {sample}")

    return len(cases), len(cases) - successes


def main():
    print("SLI-KUBE AUTOMATED FUZZ TESTING")
    print(f"Random seed: {SEED}")

    values = [
        None, "", " ", 0, True, [], {},
        "username", "password", "key",
        "\x00", "测试", "A" * 10000
    ]
    values += [random_value() for _ in range(ITERATIONS)]
    single_cases = [(value,) for value in values]

    targets = [
        ("scanner.isValidUserName", scanner.isValidUserName,
         single_cases),
        ("scanner.isValidPasswordName", scanner.isValidPasswordName,
         single_cases),
        ("scanner.isValidKey", scanner.isValidKey,
         single_cases),
        ("scanner.checkIfValidSecret", scanner.checkIfValidSecret,
         single_cases),
        ("scanner.checkIfValidKeyValue", scanner.checkIfValidKeyValue,
         single_cases)
    ]

    for name, function, key in [
        ("scanUserName", scanner.scanUserName, "username"),
        ("scanPasswords", scanner.scanPasswords, "password"),
        ("scanKeys", scanner.scanKeys, "key")
    ]:
        cases = [
            (key, [random_value() for _ in range(rng.randint(0, 10))])
            for _ in range(ITERATIONS)
        ]
        cases += [(key, []), (key, [None]), (key, [random_string()])]
        targets.append(("scanner." + name, function, cases))

    document_cases = [
        ([],),
        ([{}],),
        ([[]],),
        ([None],),
        ([{1: "a"}, {1: "b"}],)
    ]

    for _ in range(ITERATIONS):
        document_cases.append((
            [{random_string(): random_value()},
             {random_string(): random_value()}],
        ))

    targets.append((
        "parser.getSingleDict4MultiDocs",
        parser.getSingleDict4MultiDocs,
        document_cases
    ))

    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        directory_cases = []

        for i in range(ITERATIONS):
            folder = root / f"case_{i}"
            folder.mkdir()

            if i % 2 == 0:
                (folder / "sample.txt").write_text(random_string())

            directory_cases.append((str(folder),))

        targets.append((
            "scanner.runScanner",
            scanner.runScanner,
            directory_cases
        ))

        total_cases = 0
        total_errors = 0

        for name, function, cases in targets:
            count, errors = fuzz_method(name, function, cases)
            total_cases += count
            total_errors += errors

    print("\n========== FUZZING SUMMARY ==========")
    print(f"Methods fuzzed: {len(targets)}")
    print(f"Total inputs tested: {total_cases}")
    print(f"Completed without exceptions: {total_cases - total_errors}")
    print(f"Total exceptions: {total_errors}")
    print("Fuzz testing completed.")


if __name__ == "__main__":
    from forensics import configure_forensics
    configure_forensics()
    main()
