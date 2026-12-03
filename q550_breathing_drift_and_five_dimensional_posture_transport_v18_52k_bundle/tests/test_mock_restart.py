#!/usr/bin/env python3
"""Mock global-xi drive and material-time seam, no Q550 nonlinear calculation."""
from pathlib import Path
import importlib.util,sys
import numpy as np
from types import SimpleNamespace
p=Path(__file__).resolve().parents[1]/'scripts/run_audit.py'
s=importlib.util.spec_from_file_location('v1852k_mock',p);m=importlib.util.module_from_spec(s)
sys.modules[s.name]=m;s.loader.exec_module(m)
def field(x,z):
    f=np.zeros(11);f[0]=x;f[10]=2.;return f
fake=SimpleNamespace(model_rhs=lambda *args:field)
z=np.zeros(11);z[0]=10.;z[10]=10.8
sol=m.resume(fake,{},None,None,None,None,z,6.8,1e-11,1e-12,.04)
assert abs(sol.y[0,-1]-(10.+.5*(6.8**2-6.4**2)))<1e-9
assert abs(sol.y[10,-1]-(10.8+2.*(6.8-6.4)))<1e-9
assert np.allclose(sol.sol(6.4),z,atol=1e-11)
print('MOCK GLOBAL-XI + MATERIAL CLOCK SEAM PASS')
