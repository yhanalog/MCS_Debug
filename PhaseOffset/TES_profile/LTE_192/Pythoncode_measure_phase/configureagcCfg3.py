import os
import adrv9001_python_wrappers.analog_devices_eval_client_adrv9001_device as adrv9001_types
from adrv9001_python_wrappers import flags
flags.DEEP_PRINT = True
configure_agc_cfg_power_3 = adrv9001_types.adrv9001_PowerDetector_t(True, 10, 4, 2, 4, 10, 2, 0, 0, 0, 7, 4, 4, adrv9001_types.adrv9001_GpioPinCrumbSel_e.ADRV9001_GPIO_PIN_CRUMB_UNASSIGNED, 
                                        adrv9001_types.adrv9001_GpioPinCrumbSel_e.ADRV9001_GPIO_PIN_CRUMB_UNASSIGNED)
configure_agc_cfg_peak_3 = adrv9001_types.adrv9001_PeakDetector_t(50, 2, 4, 26, 18, 6, 3, 4, 0, False, 1, 1, 8191, 5826, 8230, 5812, 6, 3, 4, 6, 4, 4, 
                                       0, 3, 3, adrv9001_types.adrv9001_GpioPinCrumbSel_e.ADRV9001_GPIO_PIN_CRUMB_UNASSIGNED, 
                                       adrv9001_types.adrv9001_GpioPinCrumbSel_e.ADRV9001_GPIO_PIN_CRUMB_UNASSIGNED)
configure_agc_cfg_3 = adrv9001_types.adrv9001_GainControlCfg_t(4, 255, 195, 11520, 10, 16, False, 3, adrv9001_types.adrv9001_RxGainControlDetectionMode_e.ADRV9001_RX_GAIN_CONTROL_DETECTION_MODE_PEAK, 
                                         False, 255, False, False, configure_agc_cfg_power_3, 
                                         configure_agc_cfg_peak_3, adrv9001_types.adrv9001_ExtLna_t(0), 
                                         True, adrv9001_types.adrv9001_GpioPin_e.ADRV9001_GPIO_UNASSIGNED, 
                                         adrv9001_types.adrv9001_AgcFreezeType_e.ADRV9001_RX_AGC_HW_FREEZE)
