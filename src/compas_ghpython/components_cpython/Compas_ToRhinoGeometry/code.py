# r: compas>=2.14.1
"""
Draws COMPAS geometry in Grasshopper.

"""

from typing import Any

import Grasshopper

from compas.scene import Scene


class CompasToRhinoGeometry(Grasshopper.Kernel.GH_ScriptInstance):
    def RunScript(self, cg: Any):
        if not cg:
            return None

        return Scene(context="Grasshopper").add(cg).draw()
