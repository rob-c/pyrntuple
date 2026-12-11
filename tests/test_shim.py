from __future__ import annotations

import warnings


def test_pyrntuple_forwards_to_pyrootfile_rntuple() -> None:
    import pyrootfile.jagged
    import pyrootfile.rntuple

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        import pyrntuple
        import pyrntuple.jagged
        import pyrntuple.reader

    assert pyrntuple.RNTuple is pyrootfile.rntuple.RNTuple
    assert pyrntuple.jagged is pyrootfile.jagged
    assert pyrntuple.reader is pyrootfile.rntuple.reader
