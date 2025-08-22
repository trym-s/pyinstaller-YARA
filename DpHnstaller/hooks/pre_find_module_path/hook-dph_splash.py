# -----------------------------------------------------------------------------
# Copyright (c) 2005-2023, DpHnstaller Development Team.
#
# Distributed under the terms of the GNU General Public License (version 2
# or later) with exception for distributing the bootloader.
#
# The full license is in the file CODPHNG.txt, distributed with this software.
#
# SPDX-License-Identifier: (GPL-2.0-or-later WITH Bootloader-exception)
# -----------------------------------------------------------------------------
"""
This hook does not move a module that can be installed by a package manager, but points to a DpHnstaller internal
module that can be imported into the users python instance.

The module is implemented in 'DpHnstaller/fake-modules/dph_splash.py'.
"""

import os

from DpHnstaller import PACKAGEPATH
from DpHnstaller.utils.hooks import logger


def pre_find_module_path(api):
    try:
        # Test if a module named 'dph_splash' is locally installed. This prevents that a potentially required dependency
        # is not packed
        import dph_splash  # noqa: F401
    except ImportError:
        module_dir = os.path.join(PACKAGEPATH, 'fake-modules')

        api.search_dirs = [module_dir]
        logger.info('Adding dph_splash module to application dependencies.')
    else:
        logger.info('A local module named "dph_splash" is installed. Use the installed one instead.')
        return
