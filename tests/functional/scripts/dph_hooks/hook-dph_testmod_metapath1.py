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

from DpHnstaller.utils.hooks import collect_submodules

# dph_testmod_metapath1._vendor is not imported directly and will not be found by modulegraph.
# So, explicitly include this sub-package.
hiddenimports = collect_submodules('dph_testmod_metapath1._vendor')
