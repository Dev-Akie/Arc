// SPDX-License-Identifier: Apache-2.0

public int main() {
    var value = 49;
    {
        var inner = 1;
        value += inner;
    };
    return value;
};

