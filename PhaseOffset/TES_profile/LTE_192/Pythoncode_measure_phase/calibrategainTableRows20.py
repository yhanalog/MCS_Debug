import os
import adrv9001_python_wrappers.analog_devices_eval_client_adrv9001_device as adrv9001_types
from adrv9001_python_wrappers import flags
flags.DEEP_PRINT = True
calibrate_gain_table_rows_20 = [adrv9001_types.adrv9001_RxGainTableRow_t()] * 69
