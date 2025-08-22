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


class DphBlockCipher:
    def __init__(self, key=None):
        from DpHnstaller.exceptions import RemovedCipherFeatureError
        raise RemovedCipherFeatureError("Please remove cipher and block_cipher parameters from your spec file.")
