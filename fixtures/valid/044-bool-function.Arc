// SPDX-License-Identifier: Apache-2.0

private bool enabled() {
    return true;
};

public int main() {
    if (enabled()) {
        return 44;
    };
    return 0;
};

