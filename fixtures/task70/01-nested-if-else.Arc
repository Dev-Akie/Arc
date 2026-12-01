// SPDX-License-Identifier: Apache-2.0

public int main() {
    var result = 0;
    if (true) {
        if (false) {
            result = 11;
        } else {
            result = 12;
        };
    } else {
        result = 13;
    };
    return result;
};
