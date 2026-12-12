"""
Generate complete single-board KiCad 10 project for the Mechanical Wave Driver Voltage Amplifier (OPA548T)
with integrated 24 V DC -> isolated +/-12 V (Mean Well DKMW30G-12) + LC filter power supply:
  - kicad/wave_driver_opa548.kicad_pro
  - kicad/wave_driver_opa548.kicad_sch
  - kicad/wave_driver_opa548.kicad_pcb  (120 x 75 mm, 2-layer)
  - kicad/BOM.csv
  - kicad/BOM.md
"""
import csv
import math
import os
import re
import uuid

KICAD_DIR = os.path.dirname(os.path.abspath(__file__))
FP_ROOT = r"C:\Program Files\KiCad\10.0\share\kicad\footprints"


def uid():
    return str(uuid.uuid4())


# =============================================================================
# 1. KiCad Project File (.kicad_pro)
# =============================================================================
def write_kicad_pro():
    content = """{
  "board": {
    "design_settings": {
      "defaults": {
        "board_outline_line_width": 0.1,
        "copper_line_width": 0.25,
        "copper_text_size_h": 1.5,
        "copper_text_size_v": 1.5,
        "copper_text_thickness": 0.3,
        "silk_line_width": 0.15,
        "silk_text_size_h": 1.0,
        "silk_text_size_v": 1.0,
        "silk_text_thickness": 0.15
      },
      "rules": {
        "min_clearance": 0.25,
        "min_copper_edge_clearance": 0.5,
        "min_hole_clearance": 0.25,
        "min_hole_to_hole": 0.25,
        "min_silk_clearance": 0.1,
        "min_through_hole_diameter": 0.3,
        "min_track_width": 0.25,
        "min_via_annular_width": 0.15,
        "min_via_diameter": 0.6
      }
    },
    "layer_presets": [],
    "viewports": []
  },
  "boards": [],
  "cvpcb": {
    "equivalence_files": []
  },
  "erc": {
    "erc_exclusions": [],
    "meta": {
      "version": 0
    },
    "pin_map": [
      [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 2],
      [0, 2, 0, 1, 0, 0, 1, 0, 2, 0, 1, 2],
      [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 2],
      [0, 1, 0, 0, 0, 0, 1, 1, 2, 1, 1, 2],
      [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 2],
      [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
      [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 2],
      [0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 2],
      [0, 2, 0, 2, 0, 0, 1, 0, 2, 0, 1, 2],
      [0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 2],
      [0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 2],
      [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
    ],
    "rule_severities": {
      "bus_definition_conflict": "error",
      "bus_entry_needed": "error",
      "bus_to_bus_conflict": "error",
      "bus_to_net_conflict": "error",
      "conflicting_netclass": "error",
      "different_unit_footprint": "error",
      "different_unit_net": "error",
      "duplicate_reference": "error",
      "duplicate_sheet_names": "error",
      "endpoint_off_grid": "warning",
      "extra_units": "error",
      "global_label_dangling": "warning",
      "hier_label_mismatch": "error",
      "label_dangling": "error",
      "lib_symbol_issues": "ignore",
      "missing_bidi_pin": "warning",
      "missing_input_pin": "warning",
      "missing_power_pin": "error",
      "missing_unit": "warning",
      "multiple_net_names": "warning",
      "net_not_bus_member": "error",
      "no_connect_connected": "error",
      "no_connect_dangling": "warning",
      "pin_not_connected": "error",
      "pin_not_driven": "error",
      "pin_to_pin": "warning",
      "power_pin_not_driven": "error",
      "similar_labels": "warning",
      "simulation_model_issue": "ignore",
      "unannotated": "error",
      "unit_value_mismatch": "error",
      "unresolved_variable": "error",
      "wire_dangling": "error"
    }
  },
  "libraries": {
    "pinned_footprint_libs": [],
    "pinned_symbol_libs": []
  },
  "meta": {
    "filename": "wave_driver_opa548.kicad_pro",
    "version": 1
  },
  "net_settings": {
    "classes": [
      {
        "bus_width": 12,
        "clearance": 0.25,
        "diff_pair_gap": 0.25,
        "diff_pair_via_gap": 0.25,
        "diff_pair_width": 0.2,
        "line_style": 0,
        "microvia_diameter": 0.3,
        "microvia_drill": 0.1,
        "name": "Default",
        "pcb_color": "rgba(0, 0, 0, 0.000)",
        "schematic_color": "rgba(0, 0, 0, 0.000)",
        "track_width": 0.4,
        "via_diameter": 0.8,
        "via_drill": 0.4,
        "wire_width": 6
      },
      {
        "bus_width": 12,
        "clearance": 0.3,
        "diff_pair_gap": 0.25,
        "diff_pair_via_gap": 0.25,
        "diff_pair_width": 0.2,
        "line_style": 0,
        "microvia_diameter": 0.3,
        "microvia_drill": 0.1,
        "name": "Power",
        "pcb_color": "rgba(0, 0, 0, 0.000)",
        "schematic_color": "rgba(0, 0, 0, 0.000)",
        "track_width": 1.2,
        "via_diameter": 1.2,
        "via_drill": 0.6,
        "wire_width": 6
      }
    ],
    "meta": {
      "version": 3
    },
    "net_colors": null,
    "netclass_assignments": {
      "+12V": ["Power"],
      "-12V": ["Power"],
      "DRV_TOP": ["Power"],
      "GND": ["Power"],
      "OUT_AMP": ["Power"],
      "VIN_24V": ["Power"],
      "VIN_NEG": ["Power"],
      "VP_RAW": ["Power"],
      "VN_RAW": ["Power"]
    },
    "netclass_patterns": []
  },
  "pcbnew": {
    "last_paths": {
      "gencad": "",
      "idf": "",
      "netlist": "",
      "specctra_dsn": "",
      "step": "",
      "vrml": ""
    },
    "page_layout_descr_file": ""
  },
  "schematic": {
    "legacy_lib_dir": "",
    "legacy_lib_list": []
  },
  "sheets": [
    [
      "a1b2c3d4-0001-4000-8000-000000000001",
      "Root"
    ]
  ],
  "text_variables": {}
}
"""
    with open(os.path.join(KICAD_DIR, "wave_driver_opa548.kicad_pro"), "w", encoding="utf-8") as f:
        f.write(content)


# =============================================================================
# 2. KiCad Schematic (.kicad_sch)
# =============================================================================
def build_lib_symbols():
    return """
  (lib_symbols
    (symbol "Custom:OPA548T" (in_bom yes) (on_board yes)
      (property "Reference" "U" (at -10.16 11.43 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Value" "OPA548T" (at -10.16 8.89 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Footprint" "Package_TO_SOT_THT:TO-220-7_P2.54x3.7mm_StaggerOdd_Lead3.8mm_Vertical" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "https://www.ti.com/lit/ds/symlink/opa548.pdf" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "OPA548T_0_1"
        (polyline (pts (xy -10.16 10.16) (xy 10.16 0) (xy -10.16 -10.16) (xy -10.16 10.16)) (stroke (width 0.254) (type default)) (fill (type background)))
        (polyline (pts (xy -8.89 -5.08) (xy -7.112 -5.08)) (stroke (width 0.2) (type default)) (fill (type none)))
        (polyline (pts (xy -8.001 -5.969) (xy -8.001 -4.191)) (stroke (width 0.2) (type default)) (fill (type none)))
        (polyline (pts (xy -8.89 5.08) (xy -7.112 5.08)) (stroke (width 0.2) (type default)) (fill (type none)))
      )
      (symbol "OPA548T_1_1"
        (pin input line (at -15.24 -5.08 0) (length 5.08) (name "+IN" (effects (font (size 1.016 1.016)))) (number "1" (effects (font (size 1.016 1.016)))))
        (pin input line (at -15.24 5.08 0) (length 5.08) (name "-IN" (effects (font (size 1.016 1.016)))) (number "2" (effects (font (size 1.016 1.016)))))
        (pin passive line (at -5.08 -12.7 90) (length 5.08) (name "ILIM" (effects (font (size 1.016 1.016)))) (number "3" (effects (font (size 1.016 1.016)))))
        (pin power_in line (at 0 -10.16 90) (length 5.08) (name "V-" (effects (font (size 1.016 1.016)))) (number "4" (effects (font (size 1.016 1.016)))))
        (pin power_in line (at 0 10.16 270) (length 5.08) (name "V+" (effects (font (size 1.016 1.016)))) (number "5" (effects (font (size 1.016 1.016)))))
        (pin output line (at 15.24 0 180) (length 5.08) (name "OUT" (effects (font (size 1.016 1.016)))) (number "6" (effects (font (size 1.016 1.016)))))
        (pin bidirectional line (at 5.08 -7.62 90) (length 5.08) (name "E/S" (effects (font (size 1.016 1.016)))) (number "7" (effects (font (size 1.016 1.016)))))
      )
    )
    (symbol "Custom:DKMW30G-12" (in_bom yes) (on_board yes)
      (property "Reference" "PS" (at -7.62 11.43 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Value" "DKMW30G-12" (at -7.62 -11.43 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Footprint" "Converter_DCDC:Converter_DCDC_Cincon_EC5BExx_Dual_THT" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "https://www.meanwell.com/webapp/product/search.aspx?prod=DKMW30" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "DKMW30G-12_0_1"
        (rectangle (start -10.16 10.16) (end 10.16 -10.16) (stroke (width 0.254) (type default)) (fill (type background)))
      )
      (symbol "DKMW30G-12_1_1"
        (pin power_in line (at -15.24 5.08 0) (length 5.08) (name "+Vin" (effects (font (size 1.016 1.016)))) (number "1" (effects (font (size 1.016 1.016)))))
        (pin power_in line (at -15.24 -5.08 0) (length 5.08) (name "-Vin" (effects (font (size 1.016 1.016)))) (number "2" (effects (font (size 1.016 1.016)))))
        (pin power_out line (at 15.24 5.08 180) (length 5.08) (name "+Vout" (effects (font (size 1.016 1.016)))) (number "3" (effects (font (size 1.016 1.016)))))
        (pin power_out line (at 15.24 0 180) (length 5.08) (name "COM" (effects (font (size 1.016 1.016)))) (number "4" (effects (font (size 1.016 1.016)))))
        (pin power_out line (at 15.24 -5.08 180) (length 5.08) (name "-Vout" (effects (font (size 1.016 1.016)))) (number "5" (effects (font (size 1.016 1.016)))))
        (pin input line (at -5.08 -15.24 90) (length 5.08) (name "R.C." (effects (font (size 1.016 1.016)))) (number "6" (effects (font (size 1.016 1.016)))))
      )
    )
    (symbol "Device:R" (pin_numbers hide) (pin_names (offset 0)) (in_bom yes) (on_board yes)
      (property "Reference" "R" (at 2.032 0 90) (effects (font (size 1.27 1.27))))
      (property "Value" "R" (at 0 0 90) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at -1.778 0 90) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "R_0_1"
        (rectangle (start -1.016 -2.54) (end 1.016 2.54) (stroke (width 0.254) (type default)) (fill (type none)))
      )
      (symbol "R_1_1"
        (pin passive line (at 0 3.81 270) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 0 -3.81 90) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Device:L" (pin_numbers hide) (pin_names (offset 0)) (in_bom yes) (on_board yes)
      (property "Reference" "L" (at 2.032 0 90) (effects (font (size 1.27 1.27))))
      (property "Value" "L" (at 0 0 90) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "L_0_1"
        (arc (start 0 -2.54) (mid 0.6323 -1.905) (end 0 -1.27) (stroke (width 0.254) (type default)) (fill (type none)))
        (arc (start 0 -1.27) (mid 0.6323 -0.635) (end 0 0) (stroke (width 0.254) (type default)) (fill (type none)))
        (arc (start 0 0) (mid 0.6323 0.635) (end 0 1.27) (stroke (width 0.254) (type default)) (fill (type none)))
        (arc (start 0 1.27) (mid 0.6323 1.905) (end 0 2.54) (stroke (width 0.254) (type default)) (fill (type none)))
      )
      (symbol "L_1_1"
        (pin passive line (at 0 3.81 270) (length 1.27) (name "1" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 0 -3.81 90) (length 1.27) (name "2" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Device:Polyfuse" (pin_numbers hide) (pin_names (offset 0)) (in_bom yes) (on_board yes)
      (property "Reference" "F" (at 2.032 0 90) (effects (font (size 1.27 1.27))))
      (property "Value" "Polyfuse" (at 0 0 90) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "Polyfuse_0_1"
        (rectangle (start -1.016 -2.54) (end 1.016 2.54) (stroke (width 0.254) (type default)) (fill (type none)))
        (polyline (pts (xy -1.524 -1.524) (xy 1.524 1.524)) (stroke (width 0.2) (type default)) (fill (type none)))
      )
      (symbol "Polyfuse_1_1"
        (pin passive line (at 0 3.81 270) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 0 -3.81 90) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Device:C" (pin_numbers hide) (pin_names (offset 0.254)) (in_bom yes) (on_board yes)
      (property "Reference" "C" (at 0.635 2.54 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Value" "C" (at 0.635 -2.54 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Footprint" "" (at 0.9652 -3.81 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "C_0_1"
        (polyline (pts (xy -2.032 -0.762) (xy 2.032 -0.762)) (stroke (width 0.508) (type default)) (fill (type none)))
        (polyline (pts (xy -2.032 0.762) (xy 2.032 0.762)) (stroke (width 0.508) (type default)) (fill (type none)))
      )
      (symbol "C_1_1"
        (pin passive line (at 0 3.81 270) (length 2.794) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 0 -3.81 90) (length 2.794) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Device:C_Polarized" (pin_numbers hide) (pin_names (offset 0.254)) (in_bom yes) (on_board yes)
      (property "Reference" "C" (at 0.635 2.54 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Value" "C_Polarized" (at 0.635 -2.54 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "C_Polarized_0_1"
        (rectangle (start -2.032 0.508) (end 2.032 1.016) (stroke (width 0.254) (type default)) (fill (type none)))
        (rectangle (start -2.032 -1.016) (end 2.032 -0.508) (stroke (width 0.254) (type default)) (fill (type outline)))
        (polyline (pts (xy -1.778 2.032) (xy -0.762 2.032)) (stroke (width 0.2) (type default)) (fill (type none)))
        (polyline (pts (xy -1.27 1.524) (xy -1.27 2.54)) (stroke (width 0.2) (type default)) (fill (type none)))
      )
      (symbol "C_Polarized_1_1"
        (pin passive line (at 0 3.81 270) (length 2.794) (name "+" (effects (font (size 1.016 1.016)))) (number "1" (effects (font (size 1.016 1.016)))))
        (pin passive line (at 0 -3.81 90) (length 2.794) (name "-" (effects (font (size 1.016 1.016)))) (number "2" (effects (font (size 1.016 1.016)))))
      )
    )
    (symbol "Device:D_Schottky" (pin_numbers hide) (pin_names (offset 1.016) hide) (in_bom yes) (on_board yes)
      (property "Reference" "D" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
      (property "Value" "D_Schottky" (at 0 -2.54 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "D_Schottky_0_1"
        (polyline (pts (xy -1.27 1.27) (xy -1.27 -1.27) (xy 1.27 0) (xy -1.27 1.27)) (stroke (width 0.254) (type default)) (fill (type none)))
        (polyline (pts (xy 0.762 1.27) (xy 1.27 1.27) (xy 1.27 -1.27) (xy 1.778 -1.27)) (stroke (width 0.254) (type default)) (fill (type none)))
      )
      (symbol "D_Schottky_1_1"
        (pin passive line (at 3.81 0 180) (length 2.54) (name "K" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at -3.81 0 0) (length 2.54) (name "A" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Device:LED" (pin_numbers hide) (pin_names (offset 1.016) hide) (in_bom yes) (on_board yes)
      (property "Reference" "D" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
      (property "Value" "LED" (at 0 -2.54 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "LED_0_1"
        (polyline (pts (xy -1.27 1.27) (xy -1.27 -1.27) (xy 1.27 0) (xy -1.27 1.27)) (stroke (width 0.254) (type default)) (fill (type none)))
        (polyline (pts (xy 1.27 1.27) (xy 1.27 -1.27)) (stroke (width 0.254) (type default)) (fill (type none)))
      )
      (symbol "LED_1_1"
        (pin passive line (at 3.81 0 180) (length 2.54) (name "K" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at -3.81 0 0) (length 2.54) (name "A" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Connector:Barrel_Jack_Switch" (pin_names (offset 1.016)) (in_bom yes) (on_board yes)
      (property "Reference" "J" (at 0 6.35 0) (effects (font (size 1.27 1.27))))
      (property "Value" "24V_DC_IN" (at 0 -6.35 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "Barrel_Jack_Switch_0_1"
        (rectangle (start -2.54 5.08) (end 2.54 -5.08) (stroke (width 0.254) (type default)) (fill (type background)))
      )
      (symbol "Barrel_Jack_Switch_1_1"
        (pin passive line (at 5.08 2.54 180) (length 2.54) (name "+" (effects (font (size 1.016 1.016)))) (number "1" (effects (font (size 1.016 1.016)))))
        (pin passive line (at 5.08 -2.54 180) (length 2.54) (name "-" (effects (font (size 1.016 1.016)))) (number "2" (effects (font (size 1.016 1.016)))))
        (pin passive line (at 5.08 0 180) (length 2.54) (name "SW" (effects (font (size 1.016 1.016)))) (number "3" (effects (font (size 1.016 1.016)))))
      )
    )
    (symbol "Connector:Conn_Coaxial" (pin_names (offset 1.016)) (in_bom yes) (on_board yes)
      (property "Reference" "J" (at 0 5.08 0) (effects (font (size 1.27 1.27))))
      (property "Value" "BNC" (at 0 -5.08 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "Conn_Coaxial_0_1"
        (rectangle (start -2.54 3.81) (end 2.54 -3.81) (stroke (width 0.254) (type default)) (fill (type background)))
      )
      (symbol "Conn_Coaxial_1_1"
        (pin passive line (at 5.08 1.27 180) (length 2.54) (name "In" (effects (font (size 1.016 1.016)))) (number "1" (effects (font (size 1.016 1.016)))))
        (pin passive line (at 5.08 -1.27 180) (length 2.54) (name "Ext" (effects (font (size 1.016 1.016)))) (number "2" (effects (font (size 1.016 1.016)))))
      )
    )
    (symbol "Connector:Screw_Terminal_01x02" (pin_names (offset 1.016)) (in_bom yes) (on_board yes)
      (property "Reference" "J" (at 0 5.08 0) (effects (font (size 1.27 1.27))))
      (property "Value" "Screw_Terminal_01x02" (at 0 -5.08 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "Screw_Terminal_01x02_0_1"
        (rectangle (start -2.54 3.81) (end 2.54 -3.81) (stroke (width 0.254) (type default)) (fill (type background)))
      )
      (symbol "Screw_Terminal_01x02_1_1"
        (pin passive line (at -5.08 1.27 0) (length 2.54) (name "1" (effects (font (size 1.016 1.016)))) (number "1" (effects (font (size 1.016 1.016)))))
        (pin passive line (at -5.08 -1.27 0) (length 2.54) (name "2" (effects (font (size 1.016 1.016)))) (number "2" (effects (font (size 1.016 1.016)))))
      )
    )
    (symbol "Connector:TestPoint" (pin_numbers hide) (pin_names (offset 0.762) hide) (in_bom yes) (on_board yes)
      (property "Reference" "TP" (at 0 4.445 0) (effects (font (size 1.27 1.27))))
      (property "Value" "TestPoint" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "TestPoint_0_1"
        (circle (center 0 0.762) (radius 0.762) (stroke (width 0.254) (type default)) (fill (type none)))
      )
      (symbol "TestPoint_1_1"
        (pin passive line (at 0 -2.54 90) (length 2.54) (name "1" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Mechanical:MountingHole" (in_bom no) (on_board yes)
      (property "Reference" "H" (at 0 3.81 0) (effects (font (size 1.27 1.27))))
      (property "Value" "MountingHole" (at 0 -3.81 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "MountingHole_0_1"
        (circle (center 0 0) (radius 2.54) (stroke (width 0.254) (type default)) (fill (type none)))
        (circle (center 0 0) (radius 1.27) (stroke (width 0.254) (type default)) (fill (type none)))
      )
    )
    (symbol "power:GND" (power) (pin_names (offset 0)) (in_bom yes) (on_board yes)
      (property "Reference" "#PWR" (at 0 -6.35 0) (effects (font (size 1.27 1.27)) hide))
      (property "Value" "GND" (at 0 -3.81 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "GND_0_1"
        (polyline (pts (xy 0 0) (xy 0 -1.27) (xy 1.27 -1.27) (xy 0 -2.54) (xy -1.27 -1.27) (xy 0 -1.27)) (stroke (width 0) (type default)) (fill (type none)))
      )
      (symbol "GND_1_1"
        (pin power_in line (at 0 0 270) (length 0) hide (name "GND" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "power:+12V" (power) (pin_names (offset 0)) (in_bom yes) (on_board yes)
      (property "Reference" "#PWR" (at 0 -3.81 0) (effects (font (size 1.27 1.27)) hide))
      (property "Value" "+12V" (at 0 3.556 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "+12V_0_1"
        (polyline (pts (xy -0.762 1.27) (xy 0 2.54)) (stroke (width 0) (type default)) (fill (type none)))
        (polyline (pts (xy 0 0) (xy 0 2.54)) (stroke (width 0) (type default)) (fill (type none)))
        (polyline (pts (xy 0 2.54) (xy 0.762 1.27)) (stroke (width 0) (type default)) (fill (type none)))
      )
      (symbol "+12V_1_1"
        (pin power_in line (at 0 0 90) (length 0) hide (name "+12V" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "power:-12V" (power) (pin_names (offset 0)) (in_bom yes) (on_board yes)
      (property "Reference" "#PWR" (at 0 3.81 0) (effects (font (size 1.27 1.27)) hide))
      (property "Value" "-12V" (at 0 -3.556 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "-12V_0_1"
        (polyline (pts (xy -0.762 -1.27) (xy 0 -2.54)) (stroke (width 0) (type default)) (fill (type none)))
        (polyline (pts (xy 0 0) (xy 0 -2.54)) (stroke (width 0) (type default)) (fill (type none)))
        (polyline (pts (xy 0 -2.54) (xy 0.762 -1.27)) (stroke (width 0) (type default)) (fill (type none)))
      )
      (symbol "-12V_1_1"
        (pin power_in line (at 0 0 270) (length 0) hide (name "-12V" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "power:PWR_FLAG" (power) (pin_names (offset 0)) (in_bom yes) (on_board yes)
      (property "Reference" "#FLG" (at 0 1.905 0) (effects (font (size 1.27 1.27)) hide))
      (property "Value" "PWR_FLAG" (at 0 3.81 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "PWR_FLAG_0_1"
        (polyline (pts (xy 0 0) (xy 0 1.27) (xy -1.016 1.905) (xy 0 2.54) (xy 1.016 1.905) (xy 0 1.27)) (stroke (width 0) (type default)) (fill (type none)))
      )
      (symbol "PWR_FLAG_1_1"
        (pin power_out line (at 0 0 90) (length 0) hide (name "pwr" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
      )
    )
  )"""


def sym_inst(lib_id, ref, val, x, y, rot=0, fp="", ref_off=(2.54, -2.54), val_off=(2.54, 2.54), pins=None, just=""):
    rx, ry = x + ref_off[0], y + ref_off[1]
    vx, vy = x + val_off[0], y + val_off[1]
    j_str = f" (justify {just})" if just else ""
    pin_lines = ""
    if pins:
        for p in pins:
            pin_lines += f'\n    (pin "{p}" (uuid "{uid()}"))'
    return f"""  (symbol (lib_id "{lib_id}") (at {x:.2f} {y:.2f} {rot}) (unit 1)
    (in_bom {"no" if lib_id.startswith("Mechanical") or lib_id.startswith("power") else "yes"}) (on_board {"no" if lib_id.startswith("power") else "yes"}) (dnp no)
    (uuid "{uid()}")
    (property "Reference" "{ref}" (at {rx:.2f} {ry:.2f} 0) (effects (font (size 1.27 1.27)){j_str} {"hide" if ref.startswith("#") else ""}))
    (property "Value" "{val}" (at {vx:.2f} {vy:.2f} 0) (effects (font (size 1.27 1.27)){j_str}))
    (property "Footprint" "{fp}" (at {x:.2f} {y:.2f} 0) (effects (font (size 1.27 1.27)) hide))
    (property "Datasheet" "~" (at {x:.2f} {y:.2f} 0) (effects (font (size 1.27 1.27)) hide)){pin_lines}
  )"""


def wire(x1, y1, x2, y2):
    return f'  (wire (pts (xy {x1:.2f} {y1:.2f}) (xy {x2:.2f} {y2:.2f})) (stroke (width 0) (type default)) (uuid "{uid()}"))'


def junc(x, y):
    return f'  (junction (at {x:.2f} {y:.2f}) (diameter 0) (color 0 0 0 0) (uuid "{uid()}"))'


def label(name, x, y, rot=0):
    return f'  (label "{name}" (at {x:.2f} {y:.2f} {rot}) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "{uid()}"))'


def no_conn(x, y):
    return f'  (no_connect (at {x:.2f} {y:.2f}) (uuid "{uid()}"))'


def write_kicad_sch():
    FP_OPA = "Package_TO_SOT_THT:TO-220-7_P2.54x3.7mm_StaggerOdd_Lead3.8mm_Vertical"
    FP_DCDC = "Converter_DCDC:Converter_DCDC_Cincon_EC5BExx_Dual_THT"
    FP_BARREL = "Connector_BarrelJack:BarrelJack_CUI_PJ-102AH_Horizontal"
    FP_PTC = "Fuse:Fuse_Bourns_MF-RG300"
    FP_D3A = "Diode_THT:D_DO-201AD_P12.70mm_Horizontal"
    FP_IND = "Inductor_THT:L_Radial_D10.0mm_P5.00mm_Fastron_07P"
    FP_LED = "LED_THT:LED_D3.0mm"
    FP_R0207 = "Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal"
    FP_R1W = "Resistor_THT:R_Axial_DIN0414_L11.9mm_D4.5mm_P15.24mm_Horizontal"
    FP_R5W = "Resistor_THT:R_Axial_DIN0617_L17.0mm_D6.0mm_P25.40mm_Horizontal"
    FP_CDISC = "Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm"
    FP_CELEC = "Capacitor_THT:CP_Radial_D10.0mm_P5.00mm"
    FP_DO41 = "Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal"
    FP_BNC = "Connector_Coaxial:BNC_TEConnectivity_1478035_Horizontal"
    FP_TB2 = "TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal"
    FP_TP = "TestPoint:TestPoint_Keystone_5000-5004_Miniature"
    FP_MH = "MountingHole:MountingHole_3.2mm_M3"

    elems = []

    # =========================================================================
    # TOP SECTION: OPA548T Amplifier (y = 50..125)
    # =========================================================================
    elems.append(sym_inst("Custom:OPA548T", "U1", "OPA548T", 139.70, 96.52, 0, FP_OPA,
                          ref_off=(-8.89, -11.43), val_off=(2.54, -11.43), pins=["1","2","3","4","5","6","7"]))
    elems.append(no_conn(144.78, 104.14))

    elems.append(sym_inst("power:+12V", "#PWR01", "+12V", 139.70, 81.28, 0, val_off=(0, -3.56), pins=["1"]))
    elems.append(wire(139.70, 86.36, 139.70, 81.28))

    elems.append(sym_inst("power:-12V", "#PWR02", "-12V", 139.70, 127.00, 0, val_off=(0, 3.56), pins=["1"]))
    elems.append(wire(139.70, 106.68, 139.70, 127.00))

    elems.append(sym_inst("Device:R", "R5", "75.0k", 134.62, 116.84, 0, FP_R0207,
                          ref_off=(-2.54, -1.27), val_off=(-2.54, 1.27), pins=["1","2"], just="right"))
    elems.append(wire(134.62, 109.22, 134.62, 113.03))
    elems.append(wire(134.62, 120.65, 134.62, 124.46))
    elems.append(wire(134.62, 124.46, 139.70, 124.46))
    elems.append(junc(139.70, 124.46))

    # Input Stage
    elems.append(sym_inst("Connector:Conn_Coaxial", "J1", "BNC_IN", 53.34, 102.87, 0, FP_BNC,
                          ref_off=(0, -6.35), val_off=(0, 6.35), pins=["1","2"]))
    elems.append(wire(58.42, 104.14, 58.42, 114.30))
    elems.append(sym_inst("power:GND", "#PWR03", "GND", 58.42, 114.30, 0, val_off=(0, 3.81), pins=["1"]))

    elems.append(sym_inst("Device:R", "R1", "47k", 71.12, 109.22, 0, FP_R0207,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(58.42, 101.60, 71.12, 101.60))
    elems.append(label("IN_BNC", 62.23, 101.60))
    elems.append(wire(71.12, 101.60, 71.12, 105.41))
    elems.append(junc(71.12, 101.60))
    elems.append(wire(71.12, 113.03, 71.12, 116.84))
    elems.append(sym_inst("power:GND", "#PWR04", "GND", 71.12, 116.84, 0, val_off=(0, 3.81), pins=["1"]))

    elems.append(sym_inst("Device:R", "R2", "10k", 86.36, 101.60, 90, FP_R0207,
                          ref_off=(0, -2.54), val_off=(0, 2.54), pins=["1","2"]))
    elems.append(wire(71.12, 101.60, 82.55, 101.60))
    elems.append(wire(90.17, 101.60, 124.46, 101.60))
    elems.append(label("IN_P", 104.14, 101.60))

    elems.append(sym_inst("Device:C", "C1", "100p", 99.06, 109.22, 0, FP_CDISC,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(99.06, 101.60, 99.06, 105.41))
    elems.append(junc(99.06, 101.60))
    elems.append(wire(99.06, 113.03, 99.06, 116.84))
    elems.append(sym_inst("power:GND", "#PWR05", "GND", 99.06, 116.84, 0, val_off=(0, 3.81), pins=["1"]))

    # Feedback Stage
    elems.append(sym_inst("Device:R", "R3", "10k", 114.30, 111.76, 0, FP_R0207,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(114.30, 91.44, 124.46, 91.44))
    elems.append(wire(114.30, 91.44, 114.30, 107.95))
    elems.append(wire(114.30, 115.57, 114.30, 119.38))
    elems.append(sym_inst("power:GND", "#PWR06", "GND", 114.30, 119.38, 0, val_off=(0, 3.81), pins=["1"]))

    elems.append(sym_inst("Device:C", "C2", "100p", 147.32, 68.58, 90, FP_CDISC,
                          ref_off=(0, -3.56), val_off=(0, 3.56), pins=["1","2"]))
    elems.append(wire(119.38, 91.44, 119.38, 68.58))
    elems.append(junc(119.38, 91.44))
    elems.append(wire(119.38, 68.58, 143.51, 68.58))
    elems.append(wire(151.13, 68.58, 162.56, 68.58))
    elems.append(wire(162.56, 68.58, 162.56, 96.52))
    elems.append(junc(162.56, 96.52))

    elems.append(sym_inst("Device:R", "R4", "10k", 154.94, 53.34, 90, FP_R0207,
                          ref_off=(0, -2.54), val_off=(0, 2.54), pins=["1","2"]))
    elems.append(wire(119.38, 68.58, 119.38, 53.34))
    elems.append(junc(119.38, 68.58))
    elems.append(wire(119.38, 53.34, 151.13, 53.34))
    elems.append(wire(158.75, 53.34, 213.36, 53.34))
    elems.append(wire(213.36, 53.34, 213.36, 96.52))
    elems.append(junc(213.36, 96.52))

    # Output Stage
    elems.append(wire(154.94, 96.52, 193.04, 96.52))
    elems.append(label("OUT_AMP", 163.83, 96.52))

    elems.append(sym_inst("Device:D_Schottky", "D1", "1N5819", 172.72, 86.36, 90, FP_DO41,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(172.72, 96.52, 172.72, 90.17))
    elems.append(junc(172.72, 96.52))
    elems.append(wire(172.72, 82.55, 172.72, 78.74))
    elems.append(sym_inst("power:+12V", "#PWR07", "+12V", 172.72, 78.74, 0, val_off=(0, -3.56), pins=["1"]))

    elems.append(sym_inst("Device:D_Schottky", "D2", "1N5819", 172.72, 106.68, 90, FP_DO41,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(172.72, 96.52, 172.72, 102.87))
    elems.append(wire(172.72, 110.49, 172.72, 114.30))
    elems.append(sym_inst("power:-12V", "#PWR08", "-12V", 172.72, 114.30, 0, val_off=(0, 3.56), pins=["1"]))

    elems.append(sym_inst("Device:R", "R6", "10 1W", 185.42, 104.14, 0, FP_R1W,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(185.42, 96.52, 185.42, 100.33))
    elems.append(junc(185.42, 96.52))
    elems.append(sym_inst("Device:C", "C3", "100n", 185.42, 116.84, 0, FP_CDISC,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(185.42, 107.95, 185.42, 113.03))
    elems.append(wire(185.42, 120.65, 185.42, 124.46))
    elems.append(sym_inst("power:GND", "#PWR09", "GND", 185.42, 124.46, 0, val_off=(0, 3.81), pins=["1"]))

    elems.append(sym_inst("Connector:TestPoint", "TP2", "CH2_VOUT", 193.04, 86.36, 0, FP_TP,
                          ref_off=(0, -4.44), val_off=(0, -2.54), pins=["1"]))
    elems.append(wire(193.04, 96.52, 193.04, 88.90))
    elems.append(junc(193.04, 96.52))

    elems.append(sym_inst("Device:R", "R7", "1.0 5W 1%", 200.66, 96.52, 90, FP_R5W,
                          ref_off=(0, -2.54), val_off=(0, 2.54), pins=["1","2"]))
    elems.append(wire(193.04, 96.52, 196.85, 96.52))
    elems.append(wire(204.47, 96.52, 231.14, 96.52))
    elems.append(label("DRV_TOP", 215.90, 96.52))

    elems.append(sym_inst("Connector:TestPoint", "TP1", "CH1_VDRV", 220.98, 86.36, 0, FP_TP,
                          ref_off=(0, -4.44), val_off=(0, -2.54), pins=["1"]))
    elems.append(wire(220.98, 96.52, 220.98, 88.90))
    elems.append(junc(220.98, 96.52))

    elems.append(sym_inst("Connector:Screw_Terminal_01x02", "J3", "DRV_OUT", 236.22, 97.79, 0, FP_TB2,
                          ref_off=(0, -6.35), val_off=(0, 6.35), pins=["1","2"]))
    elems.append(wire(231.14, 99.06, 231.14, 109.22))
    elems.append(sym_inst("power:GND", "#PWR10", "GND", 231.14, 109.22, 0, val_off=(0, 3.81), pins=["1"]))

    elems.append(sym_inst("Connector:TestPoint", "TP3", "GND_REF", 220.98, 109.22, 0, FP_TP,
                          ref_off=(0, -4.44), val_off=(0, -2.54), pins=["1"]))
    elems.append(wire(220.98, 111.76, 220.98, 116.84))
    elems.append(sym_inst("power:GND", "#PWR11", "GND", 220.98, 116.84, 0, val_off=(0, 3.81), pins=["1"]))

    # =========================================================================
    # BOTTOM SECTION: Integrated 24 V DC -> Isolated +/-12 V PSU + LC Filter
    # =========================================================================
    # J2: 24 V DC Barrel Jack at (35.56, 152.40) -> Pin1(+)=(40.64,149.86), Pin3(SW)=(40.64,152.40), Pin2(-)=(40.64,154.94)
    elems.append(sym_inst("Connector:Barrel_Jack_Switch", "J2", "24V_DC_IN", 35.56, 152.40, 0, FP_BARREL,
                          ref_off=(0, -7.62), val_off=(0, 7.62), pins=["1","2","3"]))
    # Tie Pin 2 & Pin 3 together (VIN_NEG)
    elems.append(wire(40.64, 152.40, 43.18, 152.40))
    elems.append(wire(43.18, 152.40, 43.18, 154.94))
    elems.append(wire(40.64, 154.94, 43.18, 154.94))
    elems.append(junc(43.18, 154.94))

    # F1: PTC Fuse (rot=90) at (50.80, 149.86) -> pins (46.99, 149.86) & (54.61, 149.86)
    elems.append(sym_inst("Device:Polyfuse", "F1", "2A PTC", 50.80, 149.86, 90, FP_PTC,
                          ref_off=(0, -3.56), val_off=(0, 3.56), pins=["1","2"]))
    elems.append(wire(40.64, 149.86, 46.99, 149.86))

    # D3: Reverse-polarity Schottky 1N5822 (rot=0: A=(-3.81,0), K=(+3.81,0)) at (63.50, 149.86)
    elems.append(sym_inst("Device:D_Schottky", "D3", "1N5822", 63.50, 149.86, 0, FP_D3A,
                          ref_off=(0, -3.56), val_off=(0, 3.56), pins=["1","2"]))
    elems.append(wire(54.61, 149.86, 59.69, 149.86))

    # Input decoupling C10 (100u 35V) & C11 (100n) across VIN_24V (y=149.86) and VIN_NEG (y=160.02)
    elems.append(wire(67.31, 149.86, 91.44, 149.86))
    elems.append(label("VIN_24V", 71.12, 149.86))
    elems.append(sym_inst("power:PWR_FLAG", "#FLG04", "PWR_FLAG", 71.12, 149.86, 0, val_off=(0, -3.81), pins=["1"]))
    elems.append(junc(71.12, 149.86))

    elems.append(wire(43.18, 154.94, 43.18, 160.02))
    elems.append(wire(43.18, 160.02, 91.44, 160.02))
    elems.append(label("VIN_NEG", 53.34, 160.02))
    elems.append(sym_inst("power:PWR_FLAG", "#FLG05", "PWR_FLAG", 60.96, 160.02, 0, val_off=(0, -3.81), pins=["1"]))
    elems.append(junc(60.96, 160.02))

    elems.append(sym_inst("Device:C_Polarized", "C10", "100u 35V", 76.20, 154.94, 0, FP_CELEC,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(76.20, 149.86, 76.20, 151.13))
    elems.append(junc(76.20, 149.86))
    elems.append(wire(76.20, 158.75, 76.20, 160.02))
    elems.append(junc(76.20, 160.02))

    elems.append(sym_inst("Device:C", "C11", "100n", 86.36, 154.94, 0, FP_CDISC,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(86.36, 149.86, 86.36, 151.13))
    elems.append(junc(86.36, 149.86))
    elems.append(wire(86.36, 158.75, 86.36, 160.02))
    elems.append(junc(86.36, 160.02))

    # PS1: Mean Well DKMW30G-12 at (106.68, 154.94)
    # Pin1(+Vin)=(91.44,149.86), Pin2(-Vin)=(91.44,160.02), Pin6(R.C.)=(101.60,170.18)
    # Pin3(+Vout)=(121.92,149.86), Pin4(COM)=(121.92,154.94), Pin5(-Vout)=(121.92,160.02)
    elems.append(sym_inst("Custom:DKMW30G-12", "PS1", "TEN 30-2422", 106.68, 154.94, 0, FP_DCDC,
                          ref_off=(-7.62, -11.43), val_off=(-7.62, 11.43), pins=["1","2","3","4","5","6"], just="left"))
    elems.append(no_conn(101.60, 170.18))  # R.C. open = always ON

    # Output rails from PS1:
    # +12V raw -> C8 (100u) -> L1 (10uH) -> +12V -> C6 (470u) & C4 (100n)
    elems.append(wire(121.92, 149.86, 134.62, 149.86))
    elems.append(wire(134.62, 149.86, 134.62, 139.70))
    elems.append(wire(134.62, 139.70, 144.78, 139.70))
    elems.append(label("VP_RAW", 135.89, 139.70))

    # C8 (100u 25V) at (139.70, 147.32) between VP_RAW (139.70) and GND (154.94)
    elems.append(sym_inst("Device:C_Polarized", "C8", "100u 25V", 139.70, 147.32, 0, FP_CELEC,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(139.70, 139.70, 139.70, 143.51))
    elems.append(junc(139.70, 139.70))
    elems.append(wire(139.70, 151.13, 139.70, 154.94))
    elems.append(junc(139.70, 154.94))

    # L1 (10uH 2A, rot=90) at (148.59, 139.70) -> pins (144.78, 139.70) & (152.40, 139.70)
    elems.append(sym_inst("Device:L", "L1", "10uH 2A", 148.59, 139.70, 90, FP_IND,
                          ref_off=(0, -3.56), val_off=(0, 3.56), pins=["1","2"]))

    # Filtered +12V bus -> C6 (470u) -> C4 (100n) -> R8/D4 LED
    elems.append(wire(152.40, 139.70, 193.04, 139.70))
    elems.append(sym_inst("power:+12V", "#PWR12", "+12V", 157.48, 139.70, 0, val_off=(0, -3.56), pins=["1"]))
    elems.append(junc(157.48, 139.70))
    elems.append(sym_inst("power:PWR_FLAG", "#FLG01", "PWR_FLAG", 162.56, 139.70, 0, val_off=(0, -3.81), pins=["1"]))
    elems.append(junc(162.56, 139.70))

    elems.append(sym_inst("Device:C_Polarized", "C6", "470u 35V", 167.64, 147.32, 0, FP_CELEC,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(167.64, 139.70, 167.64, 143.51))
    elems.append(junc(167.64, 139.70))
    elems.append(wire(167.64, 151.13, 167.64, 154.94))
    elems.append(junc(167.64, 154.94))

    elems.append(sym_inst("Device:C", "C4", "100n", 180.34, 147.32, 0, FP_CDISC,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(180.34, 139.70, 180.34, 143.51))
    elems.append(junc(180.34, 139.70))
    elems.append(wire(180.34, 151.13, 180.34, 154.94))
    elems.append(junc(180.34, 154.94))

    # Power-Good LED: R8 (2.2k) + D4 (Green LED, rot=270: A=(0,3.81) top, K=(0,-3.81) bottom)
    elems.append(sym_inst("Device:R", "R8", "2.2k", 193.04, 144.78, 0, FP_R0207,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(193.04, 139.70, 193.04, 140.97))
    elems.append(sym_inst("Device:LED", "D4", "PWR_GRN", 193.04, 152.40, 270, FP_LED,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(193.04, 148.59, 193.04, 148.59))
    elems.append(wire(193.04, 156.21, 193.04, 157.48))
    elems.append(sym_inst("power:GND", "#PWR15", "GND", 193.04, 157.48, 0, val_off=(0, 3.81), pins=["1"]))

    # GND bus from PS1 Pin 4 (COM)
    elems.append(wire(121.92, 154.94, 185.42, 154.94))
    elems.append(sym_inst("power:GND", "#PWR13", "GND", 185.42, 154.94, 0, val_off=(0, 3.81), pins=["1"]))

    # -12V raw -> C9 (100u) -> L2 (10uH) -> -12V -> C7 (470u) & C5 (100n)
    elems.append(wire(121.92, 160.02, 134.62, 160.02))
    elems.append(wire(134.62, 160.02, 134.62, 170.18))
    elems.append(wire(134.62, 170.18, 144.78, 170.18))
    elems.append(label("VN_RAW", 135.89, 170.18))

    elems.append(sym_inst("Device:C_Polarized", "C9", "100u 25V", 139.70, 162.56, 0, FP_CELEC,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(139.70, 154.94, 139.70, 158.75))
    elems.append(wire(139.70, 166.37, 139.70, 170.18))
    elems.append(junc(139.70, 170.18))

    elems.append(sym_inst("Device:L", "L2", "10uH 2A", 148.59, 170.18, 90, FP_IND,
                          ref_off=(0, -3.56), val_off=(0, 3.56), pins=["1","2"]))

    elems.append(wire(152.40, 170.18, 180.34, 170.18))
    elems.append(sym_inst("power:-12V", "#PWR14", "-12V", 157.48, 170.18, 0, val_off=(0, 3.56), pins=["1"]))
    elems.append(junc(157.48, 170.18))
    elems.append(sym_inst("power:PWR_FLAG", "#FLG03", "PWR_FLAG", 162.56, 170.18, 0, val_off=(0, -3.81), pins=["1"]))
    elems.append(junc(162.56, 170.18))

    elems.append(sym_inst("Device:C_Polarized", "C7", "470u 35V", 167.64, 162.56, 0, FP_CELEC,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(167.64, 154.94, 167.64, 158.75))
    elems.append(wire(167.64, 166.37, 167.64, 170.18))
    elems.append(junc(167.64, 170.18))

    elems.append(sym_inst("Device:C", "C5", "100n", 180.34, 162.56, 0, FP_CDISC,
                          ref_off=(2.54, -1.27), val_off=(2.54, 1.27), pins=["1","2"], just="left"))
    elems.append(wire(180.34, 154.94, 180.34, 158.75))
    elems.append(wire(180.34, 166.37, 180.34, 170.18))

    # 4x M3 Mounting Holes
    for i, hx in enumerate([210.82, 220.98, 231.14, 241.30], start=1):
        elems.append(sym_inst("Mechanical:MountingHole", f"H{i}", "M3", hx, 147.32, 0, FP_MH,
                              ref_off=(0, -3.81), val_off=(0, 3.81)))

    # Design Notes
    elems.append(f'  (text "DESIGN NOTES:\\n1. OPA548T TO-220 tab is internally connected to V- (Pin 4) -> MUST use insulating pad + shoulder washer on heatsink!\\n2. Integrated PSU: 24 V DC / 2 A wall brick (J2) -> 2A PTC + 1N5822 -> 2x1 inch 30W +/-12V DC-DC (TRACO TEN 30-2422 / CUI PQA30-D24-D12-D) -> 10 uH + 470 uF LC filter.\\n3. Fixed Gain G = 2 (R4=10k, R3=10k, C2=100pF). For G=3 swap R4=20k, C2=56pF.\\n4. R5 = 75.0k (1%) sets I_LIM ~ 0.84 A nominal (<0.95 A max) to protect the 1 A Arbor P7-1000 fuse." (at 35.56 27.94 0) (effects (font (size 1.27 1.27)) (justify left)) (uuid "{uid()}"))')

    body = "\n".join(elems)
    sch = f"""(kicad_sch (version 20231120) (generator "antigravity") (generator_version "1.0")
  (uuid "a1b2c3d4-0001-4000-8000-000000000001")
  (paper "A4")
  (title_block
    (title "Mechanical Wave Driver Voltage Amplifier (OPA548T) + Isolated +/-12V PSU")
    (date "2026-12-12")
    (rev "2.0")
    (comment 1 "DC-Coupled G=2 Linear Amplifier + 24V-to-+/-12V Isolated DC-DC Supply")
    (comment 2 "High-Side 1 Ohm Shunt for Arbor Scientific P7-1000 Impedance Z(f) Lab")
  )
{build_lib_symbols()}
{body}
  (sheet_instances
    (path "/" (page "1"))
  )
)
"""
    with open(os.path.join(KICAD_DIR, "wave_driver_opa548.kicad_sch"), "w", encoding="utf-8") as f:
        f.write(sch)


# =============================================================================
# 3. KiCad 2-Layer Single-Board PCB (120 x 75 mm)
# =============================================================================
NETS = {
    "": 0,
    "GND": 1,
    "+12V": 2,
    "-12V": 3,
    "IN_BNC": 4,
    "IN_P": 5,
    "IN_N": 6,
    "ILIM": 7,
    "OUT_AMP": 8,
    "ZOB_MID": 9,
    "DRV_TOP": 10,
    "VIN_RAW": 11,
    "VIN_FUSED": 12,
    "VIN_24V": 13,
    "VIN_NEG": 14,
    "VP_RAW": 15,
    "VN_RAW": 16,
    "LED_A": 17,
}


def load_footprint(lib_fp, ref, val, x, y, rot, pad_nets):
    lib, name = lib_fp.split(":")
    mod_path = os.path.join(FP_ROOT, lib + ".pretty", name + ".kicad_mod")
    with open(mod_path, "r", encoding="utf-8") as f:
        txt = f.read()

    txt = re.sub(r'^\(footprint\s+"[^"]+"', f'(footprint "{lib_fp}"', txt, count=1)
    txt = re.sub(r'\n\t\(version\s+\d+\)', '', txt)
    txt = re.sub(r'\n\t\(generator\s+"[^"]+"\)', '', txt)
    txt = re.sub(r'\n\t\(generator_version\s+"[^"]+"\)', '', txt)

    txt = re.sub(
        r'(\(layer\s+"F\.Cu"\))',
        f'\\1\n\t(uuid "{uid()}")\n\t(at {x:.3f} {y:.3f}' + (f' {rot}' if rot else '') + ')',
        txt,
        count=1,
    )

    txt = re.sub(r'\(property\s+"Reference"\s+"[^"]*"', f'(property "Reference" "{ref}"', txt, count=1)
    txt = re.sub(r'\(property\s+"Value"\s+"[^"]*"', f'(property "Value" "{val}"', txt, count=1)

    out = []
    pos = 0
    for m in re.finditer(r'\(pad\s+"([^"]+)"', txt):
        start = m.start()
        if start < pos:
            continue
        out.append(txt[pos:start])
        depth = 0
        i = start
        while i < len(txt):
            if txt[i] == '(':
                depth += 1
            elif txt[i] == ')':
                depth -= 1
                if depth == 0:
                    end = i + 1
                    break
            i += 1
        pad_blk = txt[start:end]
        pnum = m.group(1)
        if pnum in pad_nets:
            nname = pad_nets[pnum]
            nid = NETS[nname]
            pad_blk = pad_blk[:-1] + f' (net {nid} "{nname}"))'
        out.append(pad_blk)
        pos = end
    out.append(txt[pos:])
    txt = "".join(out)

    rad = math.radians(rot)
    c, s = math.cos(rad), math.sin(rad)
    pad_coords = {}
    for pm in re.finditer(r'\(pad\s+"([^"]+)"\s+\w+\s+\w+\s+\(at\s+([0-9.-]+)\s+([0-9.-]+)', txt):
        pnum = pm.group(1)
        dx, dy = float(pm.group(2)), float(pm.group(3))
        bx = x + dx * c + dy * s
        by = y - dx * s + dy * c
        pad_coords.setdefault(pnum, []).append((round(bx, 3), round(by, 3)))

    return txt, pad_coords


def seg(p1, p2, width, layer, net_name):
    nid = NETS[net_name]
    return f'  (segment (start {p1[0]:.3f} {p1[1]:.3f}) (end {p2[0]:.3f} {p2[1]:.3f}) (width {width:.2f}) (layer "{layer}") (net {nid}) (uuid "{uid()}"))'


def poly_route(pts, width, layer, net_name):
    return [seg(pts[i], pts[i + 1], width, layer, net_name) for i in range(len(pts) - 1)]


def write_kicad_pcb():
    # Board size: 130 mm x 75 mm (2-layer: F.Cu signal/power, B.Cu solid analog GND plane)
    # Left (X=0..54): 24 V DC input + 2"x1" isolated +/-12V DC-DC (PS1 at rot=0)
    # Center (X=56..74): LC pi-filters (C8/L1, C9/L2) + Power LED
    # Right (X=76..130): OPA548T Amplifier + Shunt + Test Points + DRV_OUT
    placements = [
        # ---- PSU INPUT SECTION (X=6..26, Y=8..38) ----
        ("Connector_BarrelJack:BarrelJack_CUI_PJ-102AH_Horizontal",
         "J2", "24V_DC_IN", 9.0, 12.0, 0, {"1": "VIN_RAW", "2": "VIN_NEG", "3": "VIN_NEG"}),
        ("Fuse:Fuse_Bourns_MF-RG300",
         "F1", "2A PTC", 7.0, 29.0, 0, {"1": "VIN_RAW", "2": "VIN_FUSED"}),
        ("Diode_THT:D_DO-201AD_P12.70mm_Horizontal",
         "D3", "1N5822", 21.0, 36.0, 180, {"1": "VIN_24V", "2": "VIN_FUSED"}),
        ("Capacitor_THT:CP_Radial_D10.0mm_P5.00mm",
         "C10", "100u 35V", 17.0, 23.0, 0, {"1": "VIN_24V", "2": "VIN_NEG"}),
        ("Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm",
         "C11", "100n", 18.0, 10.0, 0, {"1": "VIN_24V", "2": "VIN_NEG"}),

        # ---- PS1: 2"x1" Dual +/-12V 30W Isolated DC-DC (rot=0, courtyard X=27.6..53.5, Y=8.5..59.8) ----
        # Pads: 1(+Vin)=(38,24), 2(-Vin)=(43.08,24), 6(RC)=(50.7,24)
        #       3(+Vout)=(30.38,44.32), 4(COM/GND)=(40.54,44.32), 5(-Vout)=(50.7,44.32)
        ("Converter_DCDC:Converter_DCDC_Cincon_EC5BExx_Dual_THT",
         "PS1", "TEN 30-2422", 38.0, 24.0, 0,
         {"1": "VIN_24V", "2": "VIN_NEG", "3": "VP_RAW", "4": "GND", "5": "VN_RAW"}),

        # ---- LC OUTPUT FILTERS (X=58..74) ----
        # +12V filter (top): C8 -> L1 -> +12V
        ("Capacitor_THT:CP_Radial_D10.0mm_P5.00mm",
         "C8", "100u 25V", 60.0, 34.0, 0, {"1": "VP_RAW", "2": "GND"}),
        ("Inductor_THT:L_Radial_D10.0mm_P5.00mm_Fastron_07P",
         "L1", "10uH 2A", 60.0, 22.0, 0, {"1": "VP_RAW", "2": "+12V"}),
        # -12V filter (bottom): C9 -> L2 -> -12V
        ("Capacitor_THT:CP_Radial_D10.0mm_P5.00mm",
         "C9", "100u 25V", 60.0, 46.0, 0, {"1": "GND", "2": "VN_RAW"}),
        ("Inductor_THT:L_Radial_D10.0mm_P5.00mm_Fastron_07P",
         "L2", "10uH 2A", 60.0, 58.0, 0, {"1": "VN_RAW", "2": "-12V"}),

        # Power-Good LED (D4 + R8) at bottom-center (Y=68)
        ("Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal",
         "R8", "2.2k", 42.0, 67.0, 0, {"1": "+12V", "2": "LED_A"}),
        ("LED_THT:LED_D3.0mm",
         "D4", "PWR_GRN", 59.0, 67.0, 180, {"1": "GND", "2": "LED_A"}),

        # ---- AMPLIFIER SECTION (X=76..126) ----
        # U1: OPA548T at (86.0, 14.0) — tab faces top edge Y=0!
        # Pads: 1=(86.0,14) 2=(87.27,10.3) 3=(88.54,14) 4=(89.81,10.3) 5=(91.08,14) 6=(92.35,10.3) 7=(93.62,14)
        ("Package_TO_SOT_THT:TO-220-7_P2.54x3.7mm_StaggerOdd_Lead3.8mm_Vertical",
         "U1", "OPA548T", 86.0, 14.0, 0,
         {"1": "IN_P", "2": "IN_N", "3": "ILIM", "4": "-12V", "5": "+12V", "6": "OUT_AMP"}),

        # Local supply decoupling right beside U1
        ("Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm",
         "C5", "100n", 75.0, 16.0, 0, {"1": "GND", "2": "-12V"}),
        ("Capacitor_THT:CP_Radial_D10.0mm_P5.00mm",
         "C7", "470u 35V", 72.0, 23.0, 0, {"1": "GND", "2": "-12V"}),
        ("Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm",
         "C4", "100n", 102.0, 18.0, 0, {"1": "+12V", "2": "GND"}),
        ("Capacitor_THT:CP_Radial_D10.0mm_P5.00mm",
         "C6", "470u 35V", 113.0, 18.0, 0, {"1": "+12V", "2": "GND"}),

        # Input BNC (bottom-left) & input RC
        ("Connector_Coaxial:BNC_TEConnectivity_1478035_Horizontal",
         "J1", "BNC_IN", 14.0, 58.0, 0, {"1": "IN_BNC", "2": "GND"}),
        ("Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal",
         "R1", "47k", 26.0, 67.0, 0, {"1": "IN_BNC", "2": "GND"}),
        ("Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal",
         "R2", "10k", 68.0, 41.0, 0, {"1": "IN_BNC", "2": "IN_P"}),
        ("Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm",
         "C1", "100p", 81.0, 41.0, 0, {"1": "IN_P", "2": "GND"}),

        # Current limit resistor R5 (ILIM -> -12V)
        ("Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal",
         "R5", "75.0k", 78.0, 34.0, 0, {"1": "-12V", "2": "ILIM"}),

        # Feedback network (R3, C2, R4)
        ("Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal",
         "R3", "10k", 74.0, 47.0, 0, {"1": "GND", "2": "IN_N"}),
        ("Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm",
         "C2", "100p", 90.0, 38.0, 0, {"1": "IN_N", "2": "OUT_AMP"}),
        ("Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal",
         "R4", "10k", 90.0, 47.0, 0, {"1": "IN_N", "2": "DRV_TOP"}),

        # Clamp diodes D1 (OUT->+12V), D2 (-12V->OUT)
        ("Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal",
         "D1", "1N5819", 102.0, 28.0, 0, {"1": "+12V", "2": "OUT_AMP"}),
        ("Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal",
         "D2", "1N5819", 102.0, 52.0, 0, {"1": "OUT_AMP", "2": "-12V"}),

        # Zobel network (R6 10R 1W + C3 100n)
        ("Resistor_THT:R_Axial_DIN0414_L11.9mm_D4.5mm_P15.24mm_Horizontal",
         "R6", "10 1W", 90.0, 59.0, 0, {"1": "OUT_AMP", "2": "ZOB_MID"}),
        ("Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm",
         "C3", "100n", 110.0, 59.0, 0, {"1": "ZOB_MID", "2": "GND"}),

        # High-side 1.0 Ohm 5W non-inductive shunt (R7)
        ("Resistor_THT:R_Axial_DIN0617_L17.0mm_D6.0mm_P25.40mm_Horizontal",
         "R7", "1.0 5W 1%", 88.0, 67.0, 0, {"1": "OUT_AMP", "2": "DRV_TOP"}),

        # Wave Driver Output Terminal Block (J3: DRV_TOP, GND) on right edge
        ("TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal",
         "J3", "DRV_OUT", 122.0, 44.0, 270, {"1": "DRV_TOP", "2": "GND"}),

        # Oscilloscope Test Points
        ("TestPoint:TestPoint_Keystone_5000-5004_Miniature",
         "TP2", "CH2_VOUT", 116.0, 28.0, 0, {"1": "OUT_AMP"}),
        ("TestPoint:TestPoint_Keystone_5000-5004_Miniature",
         "TP1", "CH1_VDRV", 116.0, 36.0, 0, {"1": "DRV_TOP"}),
        ("TestPoint:TestPoint_Keystone_5000-5004_Miniature",
         "TP3", "GND_REF", 123.0, 58.0, 0, {"1": "GND"}),

        # 4x M3 Mounting Holes
        ("MountingHole:MountingHole_3.2mm_M3", "H1", "M3", 5.0, 5.0, 0, {}),
        ("MountingHole:MountingHole_3.2mm_M3", "H2", "M3", 125.0, 5.0, 0, {}),
        ("MountingHole:MountingHole_3.2mm_M3", "H3", "M3", 5.0, 70.0, 0, {}),
        ("MountingHole:MountingHole_3.2mm_M3", "H4", "M3", 125.0, 70.0, 0, {}),
    ]

    fp_blocks = []
    pads = {}
    for lib_fp, ref, val, x, y, rot, pnets in placements:
        blk, pcoords = load_footprint(lib_fp, ref, val, x, y, rot, pnets)
        fp_blocks.append(blk)
        pads[ref] = pcoords

    def P(ref, pin):
        return pads[ref][str(pin)][0]

    routes = []

    # ---- 1. PSU INPUT ROUTING (Isolated 24V primary, X=4..45) ----
    routes += poly_route([P("J2", 1), (4.5, 12.0), (4.5, 29.0), P("F1", 1)], 1.2, "F.Cu", "VIN_RAW")
    routes += poly_route([P("F1", 2), (12.1, 33.0), (8.3, 33.0), P("D3", 2)], 1.2, "F.Cu", "VIN_FUSED")
    routes += poly_route([P("D3", 1), (17.0, 36.0), P("C10", 1)], 1.2, "F.Cu", "VIN_24V")
    routes += poly_route([P("C10", 1), (17.0, 10.0), P("C11", 1)], 1.2, "F.Cu", "VIN_24V")
    routes += poly_route([P("C11", 1), (18.0, 6.0), (38.0, 6.0), P("PS1", 1)], 1.2, "F.Cu", "VIN_24V")
    routes += poly_route([P("J2", 2), (13.7, 18.0), P("J2", 3)], 1.2, "B.Cu", "VIN_NEG")
    routes += poly_route([P("J2", 3), (23.0, 15.0), P("C11", 2)], 1.2, "B.Cu", "VIN_NEG")
    routes += poly_route([P("C11", 2), (23.0, 23.0), P("C10", 2)], 1.2, "B.Cu", "VIN_NEG")
    routes += poly_route([P("C10", 2), (22.0, 29.0), (43.08, 29.0), P("PS1", 2)], 1.2, "B.Cu", "VIN_NEG")

    # ---- 2. PSU OUTPUT LC FILTER ROUTING ----
    # VP_RAW: PS1.3(30.38,44.32) -> (30.38,34) -> C8.1(60,34) -> L1.1(60,22) [F.Cu]
    routes += poly_route([P("PS1", 3), (30.38, 34.0), P("C8", 1)], 1.2, "F.Cu", "VP_RAW")
    routes += poly_route([P("C8", 1), P("L1", 1)], 1.2, "F.Cu", "VP_RAW")
    # VN_RAW: PS1.5(50.7,44.32) -> (50.7,51.0) -> (65.0,51.0) -> C9.2(65,46) & L2.1(60,58) [F.Cu]
    routes += poly_route([P("PS1", 5), (50.7, 51.0), (65.0, 51.0), P("C9", 2)], 1.2, "F.Cu", "VN_RAW")
    routes += poly_route([(60.0, 51.0), P("L2", 1)], 1.2, "F.Cu", "VN_RAW")

    # ---- 3. FILTERED +12V & -12V RAILS TO AMPLIFIER ----
    # +12V: L1.2(65,22) -> (65,6.0) -> (102,6.0) -> C4.1(102,18) -> C6.1(113,18) & D1.1(102,28) & U1.5(91.08,14) [F.Cu + short B.Cu to U1.5]
    routes += poly_route([P("L1", 2), (65.0, 6.0), (102.0, 6.0), P("C4", 1)], 1.2, "F.Cu", "+12V")
    routes += poly_route([(102.0, 6.0), (113.0, 6.0), P("C6", 1)], 1.2, "F.Cu", "+12V")
    routes += poly_route([P("C4", 1), P("D1", 1)], 1.2, "F.Cu", "+12V")
    routes += poly_route([P("C4", 1), (91.08, 18.0), P("U1", 5)], 1.2, "B.Cu", "+12V")
    # Power LED tap (+12V): L1.2(65,22) -> (65,16.5) -> (55.5,16.5) -> (55.5,63) -> (42,63) -> R8.1(42,67) on B.Cu
    routes += poly_route([P("L1", 2), (65.0, 16.5), (55.5, 16.5), (55.5, 63.0), (42.0, 63.0), P("R8", 1)], 0.5, "B.Cu", "+12V")
    # LED_A: R8.2(52.16,67) -> D4.2(53.46,67) [since D4 is rot=180 at (56,67): pad1(K)=(56,67), pad2(A)=(53.46,67)!]
    routes += poly_route([P("R8", 2), P("D4", 2)], 0.5, "F.Cu", "LED_A")

    # -12V: L2.2(65,58) -> B.Cu -> R5.1(78,34) -> C7.2(77,23) -> C5.2(80,16) -> U1.4(89.81,10.3) & D2.2(112.16,52)
    routes += poly_route([P("L2", 2), (71.0, 58.0), (71.0, 34.0), P("R5", 1)], 1.2, "B.Cu", "-12V")
    routes += poly_route([P("R5", 1), (78.0, 29.0), (77.0, 29.0), P("C7", 2)], 1.2, "F.Cu", "-12V")
    routes += poly_route([P("C7", 2), (80.0, 23.0), P("C5", 2)], 1.2, "F.Cu", "-12V")
    routes += poly_route([P("C5", 2), (80.0, 8.2), (89.81, 8.2), P("U1", 4)], 1.0, "F.Cu", "-12V")
    routes += poly_route([P("L2", 2), (71.0, 58.0), (71.0, 55.0), (112.16, 55.0), P("D2", 2)], 1.0, "B.Cu", "-12V")

    # ---- 4. SIGNAL & FEEDBACK ROUTING ----
    # IN_BNC: J1.1(14,56) -> R1.1(26,67) -> R2.1(68,41)
    routes += poly_route([P("J1", 1), (26.0, 56.0), P("R1", 1)], 0.5, "F.Cu", "IN_BNC")
    routes += poly_route([(26.0, 56.0), (26.0, 62.0), (68.0, 62.0), P("R2", 1)], 0.5, "F.Cu", "IN_BNC")

    # IN_P: R2.2(78.16,41) -> C1.1(81,41) -> U1.1(86,14) [F.Cu]
    routes += poly_route([P("R2", 2), P("C1", 1)], 0.5, "F.Cu", "IN_P")
    routes += poly_route([P("C1", 1), (81.0, 37.0), (85.5, 37.0), (85.5, 22.0), (86.0, 22.0), P("U1", 1)], 0.5, "F.Cu", "IN_P")

    # ILIM: U1.3(88.54,14) -> R5.2(88.16,32) [F.Cu, straight down!]
    routes += poly_route([P("U1", 3), (88.54, 28.0), (88.16, 28.0), P("R5", 2)], 0.5, "F.Cu", "ILIM")

    # IN_N: U1.2(87.27,10.3) -> B.Cu -> C2.1(90,38) -> R4.1(90,47) -> R3.2(84.16,47)
    routes += poly_route([P("U1", 2), (83.5, 10.3), (83.5, 25.0), (90.0, 25.0), P("C2", 1)], 0.4, "B.Cu", "IN_N")
    routes += poly_route([P("C2", 1), P("R4", 1)], 0.5, "F.Cu", "IN_N")
    routes += poly_route([P("R4", 1), P("R3", 2)], 0.5, "F.Cu", "IN_N")

    # ---- 5. OUTPUT, CLAMPS, ZOBEL, AND 1 OHM SHUNT ----
    # OUT_AMP: U1.6(92.35,10.3) -> (96.5,10.3) -> (96.5,38) -> C2.2(95,38) -> D1.2(112.16,28) -> TP2(116,28) -> D2.1(102,52) -> R6.1(90,59) -> R7.1(88,67)
    routes += poly_route([P("U1", 6), (96.5, 10.3), (96.5, 38.0), P("C2", 2)], 1.0, "F.Cu", "OUT_AMP")
    routes += poly_route([(96.5, 32.0), (112.16, 32.0), P("D1", 2)], 1.2, "F.Cu", "OUT_AMP")
    routes += poly_route([P("D1", 2), P("TP2", 1)], 1.0, "F.Cu", "OUT_AMP")
    routes += poly_route([(96.5, 38.0), (96.5, 52.0), P("D2", 1)], 1.2, "F.Cu", "OUT_AMP")
    routes += poly_route([(96.5, 52.0), (90.0, 52.0), P("R6", 1)], 1.2, "F.Cu", "OUT_AMP")
    routes += poly_route([P("R6", 1), (88.0, 59.0), P("R7", 1)], 1.5, "F.Cu", "OUT_AMP")

    # ZOB_MID: R6.2(105.24,59) -> C3.1(110,59)
    routes += poly_route([P("R6", 2), P("C3", 1)], 0.8, "F.Cu", "ZOB_MID")

    # DRV_TOP: R7.2(113.4,67) -> (119,67) -> (119,44) -> J3.1(122,44) -> (122,38) -> TP1(116,38) -> Kelvin feedback to R4.2(100.16,47)
    routes += poly_route([P("R7", 2), (119.0, 67.0), (119.0, 44.0), P("J3", 1)], 1.5, "F.Cu", "DRV_TOP")
    routes += poly_route([P("J3", 1), (122.0, 36.0), P("TP1", 1)], 1.2, "F.Cu", "DRV_TOP")
    routes += poly_route([P("TP1", 1), (108.0, 36.0), (108.0, 47.0), P("R4", 2)], 0.5, "F.Cu", "DRV_TOP")

    # Analog GND plane zone on B.Cu: stays clear of isolated 24V primary (X<54, Y<38)!
    gnd_zone = f"""  (zone (net 1) (net_name "GND") (layer "B.Cu") (uuid "{uid()}")
    (hatch edge 0.5)
    (connect_pads (clearance 0.35))
    (min_thickness 0.25)
    (filled_areas_thickness no)
    (fill yes (thermal_gap 0.4) (thermal_bridge_width 0.5))
    (polygon
      (pts
        (xy 55.0 1.0)
        (xy 129.0 1.0)
        (xy 129.0 74.0)
        (xy 1.0 74.0)
        (xy 1.0 40.0)
        (xy 55.0 40.0)
      )
    )
  )"""

    edge = f"""  (gr_rect (start 0 0) (end 130 75) (stroke (width 0.15) (type solid)) (fill none) (layer "Edge.Cuts") (uuid "{uid()}"))
  (gr_text "OPA548 WAVE DRIVER AMP (G=2) + ISOLATED +/-12V PSU" (at 65 72.5 0) (layer "F.SilkS") (uuid "{uid()}")
    (effects (font (size 1.4 1.4) (thickness 0.22)))
  )
  (gr_text "HEATSINK EDGE (TAB = V- ! INSULATE)" (at 90 2.5 0) (layer "F.SilkS") (uuid "{uid()}")
    (effects (font (size 1.1 1.1) (thickness 0.18)))
  )
  (gr_text "24V DC IN" (at 12.0 8.0 0) (layer "F.SilkS") (uuid "{uid()}")
    (effects (font (size 1.0 1.0) (thickness 0.15)))
  )
  (gr_text "BNC IN" (at 14.0 47.0 0) (layer "F.SilkS") (uuid "{uid()}")
    (effects (font (size 1.0 1.0) (thickness 0.15)))
  )
  (gr_text "DRV OUT" (at 122.0 54.0 0) (layer "F.SilkS") (uuid "{uid()}")
    (effects (font (size 1.0 1.0) (thickness 0.15)))
  )"""

    nets_str = "\n".join(f'  (net {nid} "{name}")' for name, nid in NETS.items())
    fps_str = "\n".join(fp_blocks)
    routes_str = "\n".join(routes)

    pcb = f"""(kicad_pcb (version 20240108) (generator "antigravity") (generator_version "1.0")
  (general
    (thickness 1.6)
    (legacy_teardrops no)
  )
  (paper "A4")
  (title_block
    (title "Mechanical Wave Driver Voltage Amplifier (OPA548T) + Isolated +/-12V PSU")
    (date "2026-12-12")
    (rev "2.0")
  )
  (layers
    (0 "F.Cu" signal)
    (31 "B.Cu" signal)
    (32 "B.Adhes" user "B.Adhesive")
    (33 "F.Adhes" user "F.Adhesive")
    (34 "B.Paste" user)
    (35 "F.Paste" user)
    (36 "B.SilkS" user "B.Silkscreen")
    (37 "F.SilkS" user "F.Silkscreen")
    (38 "B.Mask" user)
    (39 "F.Mask" user)
    (40 "Dwgs.User" user "User.Drawings")
    (41 "Cmts.User" user "User.Comments")
    (42 "Eco1.User" user "User.Eco1")
    (43 "Eco2.User" user "User.Eco2")
    (44 "Edge.Cuts" user)
    (45 "Margin" user)
    (46 "B.CrtYd" user "B.Courtyard")
    (47 "F.CrtYd" user "F.Courtyard")
    (48 "B.Fab" user)
    (49 "F.Fab" user)
  )
  (setup
    (pad_to_mask_clearance 0.05)
    (pcbplotparams
      (layerselection 0x00010fc_ffffffff)
      (plot_on_all_layers_selection 0x0000000_00000000)
      (disableapertmacros no)
      (usegerberextensions yes)
      (usegerberattributes yes)
      (usegerberadvancedattributes yes)
      (creategerberjobfile yes)
      (svgprecision 4)
      (excludeedgelayer yes)
      (plotframeref no)
      (viasonmask no)
      (mode 1)
      (useauxorigin no)
      (hpglpennumber 1)
      (hpglpenspeed 20)
      (hpglpendiameter 15.000000)
      (pdf_front_fp_property_popups yes)
      (pdf_back_fp_property_popups yes)
      (dxfpolygonmode yes)
      (dxfimperialunits yes)
      (dxfusepcbnewfont yes)
      (psnegative no)
      (psa4output no)
      (plotreference yes)
      (plotvalue yes)
      (plotfptext yes)
      (plotinvisibletext no)
      (sketchpadsonfab no)
      (subtractmaskfromsilk no)
      (outputformat 1)
      (mirror no)
      (drillshape 1)
      (scaleselection 1)
      (outputdirectory "gerbers/")
    )
  )
{nets_str}
{fps_str}
{edge}
{routes_str}
{gnd_zone}
)
"""
    with open(os.path.join(KICAD_DIR, "wave_driver_opa548.kicad_pcb"), "w", encoding="utf-8") as f:
        f.write(pcb)


# =============================================================================
# 4. Bill of Materials (BOM.csv & BOM.md)
# =============================================================================
def write_bom():
    rows = [
        ("U1", 1, "OPA548T", "TI Power Op-Amp, 7-pin TO-220 staggered (tab = V-)", "TO-220-7 Staggered", "Texas Instruments", "OPA548T", "Mouser / DigiKey", "Verify staggered lead-form OPA548T (not straight OPA548T-1)"),
        ("PS1", 1, "TEN 30-2422", "Isolated DC-DC Converter, 18-36V in -> +/-12V @ +/-1.25A (30W)", "2\"x1\" DIP-6 (50.8x25.4mm)", "TRACO / CUI / Cincon", "TEN 30-2422 (or CUI PQA30-D24-D12-D / Cincon EC5BE24-12D)", "Mouser / DigiKey", "Industry-standard 2\"x1\" dual +/-12V footprint (RECOM RP30-2412DE also fits)"),
        ("R7", 1, "1.0 Ω 5W 1%", "High-side current-sense shunt, non-inductive", "Axial 5W (P25.4mm)", "Vishay Dale / Ohmite", "LVR051R000FE73 (or Ohmite WNP5R1R0FET)", "Mouser / DigiKey", "Must be non-inductive, 1% tolerance, 3-5 W"),
        ("R6", 1, "10 Ω 1W 5%", "Zobel network resistor, metal oxide non-inductive", "Axial 1W (P15.24mm)", "Yageo / Vishay", "FMP100JR-52-10R", "Mouser / DigiKey", "Placed BEFORE 1 Ohm shunt"),
        ("R2, R3, R4", 3, "10.0 kΩ 1%", "Input series & G=2 feedback resistors, 1/4 W metal film", "Axial 1/4W (P10.16mm)", "Yageo / Vishay", "MFR-25FBF52-10K", "Mouser / DigiKey", "Swap R4 to 20.0k (+ C2=56pF) if G=3 needed"),
        ("R1", 1, "47.0 kΩ 1%", "BNC input pull-down resistor, 1/4 W metal film", "Axial 1/4W (P10.16mm)", "Yageo / Vishay", "MFR-25FBF52-47K", "Mouser / DigiKey", "Prevents floating input when BNC unplugged"),
        ("R5", 1, "75.0 kΩ 1%", "ILIM programming resistor (Pin 3 to Pin 4 V-)", "Axial 1/4W (P10.16mm)", "Yageo / Vishay", "MFR-25FBF52-75K", "Mouser / DigiKey", "Sets I_LIM ~ 0.84 A nom (<0.95 A max) to protect 1 A fuse"),
        ("R8", 1, "2.2 kΩ 1%", "Power-Good LED current-limit resistor, 1/4 W", "Axial 1/4W (P10.16mm)", "Yageo / Vishay", "MFR-25FBF52-2K2", "Mouser / DigiKey", "~4.5 mA LED current on +12 V"),
        ("L1, L2", 2, "10 µH 2A", "LC output pi-filter power inductors (low DCR < 50 mΩ)", "Radial D10mm P5.0mm", "Bourns / Wurth", "RLB1014-100ML (or Fastron 07P-100M)", "Mouser / DigiKey", "Attenuates DC-DC switching ripple by >45 dB"),
        ("F1", 1, "2A PTC", "Resettable PTC polyfuse, 30-60 V, 1.85-2.5 A hold", "Radial P5.1mm", "Bourns", "MF-R185 (or MF-R250)", "Mouser / DigiKey", "Input overcurrent protection on 24 V rail"),
        ("D3", 1, "1N5822", "Reverse-polarity protection Schottky diode (40 V, 3 A)", "DO-201AD Axial", "onsemi / Vishay", "1N5822RLG", "Mouser / DigiKey", "Protects DC-DC module from reversed 24 V barrel plug"),
        ("D1, D2", 2, "1N5819", "Output-to-rail Schottky clamp diodes (40 V, 1 A)", "DO-41 Axial", "onsemi / Vishay", "1N5819RLG", "Mouser / DigiKey", "Protects OPA548 output from voice-coil inductive kickback"),
        ("D4", 1, "Green LED", "3 mm Green Power-Good indicator LED", "T-1 (3 mm) THT", "Kingbright / Lite-On", "WP710A10GD", "Mouser / DigiKey / Local", "+12 V rail active indicator"),
        ("C1, C2", 2, "100 pF 50V C0G", "Input HF filter (C1) & nested HF feedback (C2), C0G/NP0", "Radial Disc P5.0mm", "TDK / Murata", "FG18C0G1H101JNT06", "Mouser / DigiKey", "Use C0G/NP0 dielectric for stability"),
        ("C3, C4, C5, C11", 4, "100 nF 50V X7R", "Zobel (C3), local V+/V- (C4, C5) & 24V input (C11) ceramic caps", "Radial Disc P5.0mm", "TDK / Murata", "FG28X7R1H104KNT06", "Mouser / DigiKey", "Place C4/C5 right at U1 Pins 4 & 5"),
        ("C8, C9, C10", 3, "100 µF 35V", "DC-DC input (C10) & pre-LC filter (C8, C9) low-ESR electrolytics", "Radial D10mm P5.0mm", "Nichicon / Panasonic", "EEU-FR1V101", "Mouser / DigiKey", "Note C9 polarity: (+) to GND, (-) to VN_RAW!"),
        ("C6, C7", 2, "470 µF 35V", "Post-LC bulk V+/V- electrolytic decoupling, 105°C low-ESR", "Radial D10mm P5.0mm", "Nichicon / Panasonic", "EEU-FR1V471", "Mouser / DigiKey", "Note C7 polarity: (+) to GND, (-) to -12V!"),
        ("J1", 1, "BNC_IN", "Right-angle PCB-mount 50 Ω BNC jack", "BNC Horizontal PCB", "TE Connectivity", "1478035-1 (or 5227161-1)", "Mouser / DigiKey / Local", "Connects oscilloscope waveform generator"),
        ("J2", 1, "24V_DC_IN", "PCB-mount 5.5 × 2.1 mm DC power barrel jack (center +)", "CUI PJ-102AH", "CUI Devices", "PJ-102AH", "Mouser / DigiKey / Local", "Accepts standard 24 V DC / 2 A wall brick"),
        ("J3", 1, "DRV_OUT", "2-pin 5.08 mm pitch screw terminal (DRV+ / GND)", "Phoenix MKDS 1.5/2-5.08", "Phoenix Contact / Generic", "1715721 (or generic KF301-2P)", "AliExpress / Local", "Wires to panel-mount 4 mm banana jacks"),
        ("TP1, TP2, TP3", 3, "Scope Test Points", "Miniature PCB scope probe loops (CH1_VDRV, CH2_VOUT, GND)", "Keystone 5000-5004", "Keystone Electronics", "5000 (Red) / 5001 (Black)", "Mouser / DigiKey / Local", "Easy hookup for Ch1 & Ch2 differential probe"),
        ("PSU_EXT", 1, "24 V DC / 2 A Brick", "External UL/CE-listed 24 V DC 2 A wall/desktop power adapter (5.5×2.1 mm center +)", "External Wall Brick", "Mean Well / Generic", "GST40A24-P1J (or GST60A24)", "Mouser / DigiKey / Local", "Zero exposed mains inside lab enclosure"),
        ("MECH1", 1, "TO-220 Heatsink", "Extruded aluminum TO-220 heatsink, <= 5 °C/W", "TO-220 Bolt-On", "Aavid / Generic", "529802B02500G (or >=40x30x25mm)", "AliExpress / Local", "Keeps T_J ~ 54°C normal at +/-12V"),
        ("MECH2", 1, "TO-220 Isolation Kit", "Sil-Pad / Mica insulator + M3 nylon shoulder washer + M3 screw", "TO-220 Kit", "Bergquist / Generic", "SP400-0.007-00-54 + M3 bushing", "AliExpress / Local", "MANDATORY! OPA548T tab is internally connected to V-!"),
        ("MECH3", 2, "Banana Jacks (Pair)", "Panel-mount 4 mm insulated binding posts (Red & Black)", "Panel Mount", "Generic", "4 mm Binding Post Pair", "AliExpress / Local", "For Arbor Scientific P7-1000 wave driver leads"),
        ("MECH4", 1, "Enclosure + Standoffs", "Project enclosure + 4x M3 brass standoffs/screws", "Fits 130x75mm PCB", "Generic", "150x95x50mm (approx)", "AliExpress / Local", "Ensure airflow around heatsink"),
    ]

    csv_path = os.path.join(KICAD_DIR, "BOM.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Designator", "Qty", "Value", "Description", "Package/Footprint", "Manufacturer", "MPN", "Sourcing", "Notes"])
        w.writerows(rows)

    md_lines = [
        "# Bill of Materials — Mechanical Wave Driver Amplifier (OPA548T) + Isolated ±12 V PSU",
        "",
        "## Authorized Distributor Parts (Mouser / DigiKey)",
        "| Designator | Qty | Value | Description | Suggested MPN | Notes |",
        "| :--- | :---: | :--- | :--- | :--- | :--- |",
    ]
    for r in rows:
        if "Mouser" in r[7]:
            md_lines.append(f"| **{r[0]}** | {r[1]} | `{r[2]}` | {r[3]} | `{r[6]}` | {r[8]} |")

    md_lines += [
        "",
        "## Mechanical / Enclosure / Local or AliExpress Parts",
        "| Designator | Qty | Value | Description | Suggested Spec | Notes |",
        "| :--- | :---: | :--- | :--- | :--- | :--- |",
    ]
    for r in rows:
        if "Mouser" not in r[7]:
            md_lines.append(f"| **{r[0]}** | {r[1]} | `{r[2]}` | {r[3]} | `{r[6]}` | {r[8]} |")

    with open(os.path.join(KICAD_DIR, "BOM.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines) + "\n")


if __name__ == "__main__":
    write_kicad_pro()
    write_kicad_sch()
    write_kicad_pcb()
    write_bom()
    print("Generated single-board KiCad project (OPA548T + DKMW30G-12 +/-12V PSU) and BOM.")
