def iteration_method():
    steps = []

    steps.append("Recurrence: T(n) = 3T(n/3) + n\n")

    steps.append("Expansion Steps:\n")
    steps.append("1) T(n) = 3T(n/3) + n")

    steps.append("2) T(n) = 3[3T(n/9) + n/3] + n")
    steps.append("   = 9T(n/9) + n + n")
    steps.append("   = 9T(n/9) + 2n")

    steps.append("3) T(n) = 9[3T(n/27) + n/9] + 2n")
    steps.append("   = 27T(n/27) + n + 2n")
    steps.append("   = 27T(n/27) + 3n")

    steps.append("\nGeneral Form After k Expansions:")
    steps.append("T(n) = 3^k T(n/3^k) + kn")

    steps.append("\nStopping Condition:")
    steps.append("n / 3^k = 1")
    steps.append("n = 3^k")
    steps.append("k = log_3(n)")

    steps.append("\nSubstitute k:")
    steps.append("T(n) = 3^log_3(n) T(1) + n log_3(n)")
    steps.append("T(n) = nT(1) + n log n")

    steps.append("\nFinal Asymptotic Solution:")
    steps.append("T(n) = Θ(n log n)")

    with open("iteration_results.txt", "w") as f:
        for line in steps:
            f.write(line + "\n")

    print("✅ Done! Created iteration_results.txt")

iteration_method()
