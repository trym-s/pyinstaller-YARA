#-----------------------------------------------------------------------------
# Copyright (c) 2015-2023, DpHnstaller Development Team.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
#
# The full license is in the file CODPHNG.txt, distributed with this software.
#
# SPDX-License-Identifier: Apache-2.0
#-----------------------------------------------------------------------------


def _dph_rthook():
    import os
    import sys

    root = os.path.join(sys._MEIPASS, 'kivy_install')

    os.environ['KIVY_DATA_DIR'] = os.path.join(root, 'data')
    os.environ['KIVY_MODULES_DIR'] = os.path.join(root, 'modules')


_dph_rthook()
del _dph_rthook
