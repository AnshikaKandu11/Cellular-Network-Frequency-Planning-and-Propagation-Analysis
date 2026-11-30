
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(BASE_DIR, "src")

sys.path.insert(0, SRC_DIR)

import frequency_allocation
import propagation_model
import coverage_analysis
import handoff


def main():

    print("\n======================================")
    print("   CELLULAR NETWORK PLANNING SYSTEM")
    print("======================================")

    print("\n1. GSM Frequency Planning")
    frequency_allocation.main()

    print("\n2. Okumura-Hata Propagation Analysis")
    propagation_model.main()

    print("\n3. Network Coverage Analysis")
    coverage_analysis.main()

    print("\n4. GSM Handoff Analysis")
    handoff.main()

    print("\n======================================")
    print("   ALL MODULES EXECUTED SUCCESSFULLY")
    print("======================================")


if __name__ == "__main__":
    main()
