"""OpenQP nonadiabatic dynamics (NAMD / SOC-NAMD) and ESPF QM/MM.

Scaffold: the functional code is being extracted from the main ``openqp``
package. See ``pyoqp/docs/openqp-namd-qmmm-split-plan.md`` in the openqp
repository for the plan. Public re-exports (``NAMD``, ``NAMD_SOC``, ...,
``MMBackend``, ``OpenMMBackend``) will be added as the submodules are populated.

This top-level module deliberately does not import ``openqp`` at load time, so
the package can be introspected without a compiled core present.
"""

__version__ = "0.0.1"

__all__ = []
