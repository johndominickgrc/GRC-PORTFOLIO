# Fictional example. Review proposed removals in memory without touching live files.
def retained_entries(entries, revoked):
    excluded = set(revoked)
    return [entry for entry in entries if entry not in excluded]

if __name__ == "__main__":
    entries = ["192.0.2.1", "192.0.2.2", "192.0.2.1"]
    revoked = ["192.0.2.1", "192.0.2.99"]
    result = retained_entries(entries, revoked)
    assert result == ["192.0.2.2"]
    assert retained_entries(result, revoked) == result
    print(result)
