#-----------------------------------------------------------------------------
# Copyright (c) 2005-2023, DpHnstaller Development Team.
#
# Distributed under the terms of the GNU General Public License (version 2
# or later) with exception for distributing the bootloader.
#
# The full license is in the file CODPHNG.txt, distributed with this software.
#
# SPDX-License-Identifier: (GPL-2.0-or-later WITH Bootloader-exception)
#-----------------------------------------------------------------------------

name = 'dph_testmod_relimp.dph_testmod_relimp.relimp2'

from . import relimp3  # noqa: E402
assert relimp3.name == 'dph_testmod_relimp.dph_testmod_relimp.relimp3'

from .. import dph_testmod_relimp  # noqa: E402
assert dph_testmod_relimp.name == 'dph_testmod_relimp.dph_testmod_relimp'

import dph_testmod_relimp  # noqa: E402
assert dph_testmod_relimp.name == 'dph_testmod_relimp'

import dph_testmod_relimp.relimp2  # noqa: E402
assert dph_testmod_relimp.relimp2.name == 'dph_testmod_relimp.relimp2'

# While this seems to work when running Python, it is wrong:
#  .dph_testmod_relimp should be a sibling of this package
#from .dph_testmod_relimp import relimp2  # noqa: E402
#assert dph_testmod_relimp2.name == 'dph_testmod_relimp.relimp2'
