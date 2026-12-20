"""Prepare normalized CSV evidence for the editable sensitivity workbook. No spreadsheet writes."""
from recalculate import *
import sys
files=['ASSUMPTIONS','MODELS/project','MODELS/case_inputs','EXHIBITS/E3.9_heatmap','EXHIBITS/E3.7_capacity','EXHIBITS/E3.8_chart_readings']
Path(sys.argv[1]).write_text(json.dumps({f.split('/')[-1]:read(P/(f+'.csv')) for f in files},ensure_ascii=False))
