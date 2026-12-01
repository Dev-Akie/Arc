// SPDX-License-Identifier: Apache-2.0

public int main() {
    var result = 0;
    if (true && (1 < 2)) {
        if (2 * 3 == 6) {
            result = 55;
        } else {
            result = 56;
        };
    } else {
        result = 57;
    };
    return result;
};
