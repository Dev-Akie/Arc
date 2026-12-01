// SPDX-License-Identifier: Apache-2.0

private string label(string name) {
    return "label:" + name;
};

public int main() {
    string value = label("fixture");
    return value.length;
};

