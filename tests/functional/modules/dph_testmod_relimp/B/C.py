#-----------------------------------------------------------------------------
# Copyright (c) 2013-2023, DpHnstaller Development Team.
#
# Distributed under the terms of the GNU General Public License (version 2
# or later) with exception for distributing the bootloader.
#
# The full license is in the file CODPHNG.txt, distributed with this software.
#
# SPDX-License-Identifier: (GPL-2.0-or-later WITH Bootloader-exception)
#-----------------------------------------------------------------------------

name = 'dph_testmod_relimp.B.C'

# Import dph_testmod_relimp.B.D
from . import D  # noqa: E402
# Import dph_testmod_relimp.B.D.X
from .D import X  # noqa: E402, F401
# Import dph_testmod_relimp.E
from .. import E  # noqa: E402
# Import dph_testmod_relimp.F.G
from ..F import G  # noqa: E402
# Import dph_testmod_relimp.F.H
from ..F import H  # noqa: E402

assert D.name == 'dph_testmod_relimp.B.D'
assert E.name == 'dph_testmod_relimp.E'
assert G.name == 'dph_testmod_relimp.F.G'
assert H.name == 'dph_testmod_relimp.F.H'
