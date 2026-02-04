import os
import adrv9001_python_wrappers.analog_devices_adrv9001_profile_types as adrv9001_profile_types
from adrv9001_python_wrappers import flags
flags.DEEP_PRINT = True
initialize_init_clocks_3 = adrv9001_profile_types.adrv9001_ClockSettings_t(38400, 884736000, adrv9001_profile_types.adrv9001_HsDiv_e.ADRV9001_HSDIV_4, 
                                                adrv9001_profile_types.adrv9001_ClkPllMode_e.ADRV9001_CLK_PLL_HP_MODE, 
                                                adrv9001_profile_types.adrv9001_InternalClock_Divisor_e.ADRV9001_INTERNAL_CLOCK_DIV_2, 
                                                adrv9001_profile_types.adrv9001_InternalClock_Divisor_e.ADRV9001_INTERNAL_CLOCK_DIV_6, 
                                                1, True, adrv9001_profile_types.adrv9001_ComponentPowerLevel_e.ADRV9001_COMPONENT_POWER_LEVEL_HIGH, 
                                                adrv9001_profile_types.adrv9001_ComponentPowerLevel_e.ADRV9001_COMPONENT_POWER_LEVEL_HIGH, 
                                                0, 0, 0, adrv9001_profile_types.adrv9001_PllLoMode_e.ADRV9001_INT_LO1 | adrv9001_profile_types.adrv9001_PllLoMode_e.ADRV9001_INT_LO2, 
                                                adrv9001_profile_types.adrv9001_PllLoMode_e.ADRV9001_INT_LO1 | adrv9001_profile_types.adrv9001_PllLoMode_e.ADRV9001_INT_LO2, 
                                                adrv9001_profile_types.adrv9001_ExtLoType_e.ADRV9001_EXT_LO_DIFFERENTIAL, 
                                                adrv9001_profile_types.adrv9001_ExtLoType_e.ADRV9001_EXT_LO_DIFFERENTIAL, 
                                                adrv9001_profile_types.adrv9001_RxRfInputSel_e.ADRV9001_RX_A, 
                                                adrv9001_profile_types.adrv9001_RxRfInputSel_e.ADRV9001_RX_A, 
                                                2, 2, adrv9001_profile_types.adrv9001_RfPllMcs_e.ADRV9001_RFPLLMCS_NOSYNC, 
                                                adrv9001_profile_types.adrv9001_LoSel_e.ADRV9001_LOSEL_LO1, 
                                                adrv9001_profile_types.adrv9001_LoSel_e.ADRV9001_LOSEL_LO1, 
                                                adrv9001_profile_types.adrv9001_LoSel_e.ADRV9001_LOSEL_LO1, 
                                                adrv9001_profile_types.adrv9001_LoSel_e.ADRV9001_LOSEL_LO1, 
                                                adrv9001_profile_types.adrv9001_LoDividerMode_e.ADRV9001_LO_DIV_MODE_LOW_POWER, 
                                                adrv9001_profile_types.adrv9001_LoDividerMode_e.ADRV9001_LO_DIV_MODE_LOW_POWER, 
                                                adrv9001_profile_types.adrv9001_LoDividerMode_e.ADRV9001_LO_DIV_MODE_LOW_POWER, 
                                                adrv9001_profile_types.adrv9001_LoDividerMode_e.ADRV9001_LO_DIV_MODE_LOW_POWER, 
                                                adrv9001_profile_types.adrv9001_LoGenPower_e.ADRV9001_LOGENPOWER_RFPLL_LDO, 
                                                adrv9001_profile_types.adrv9001_LoGenPower_e.ADRV9001_LOGENPOWER_RFPLL_LDO)
initialize_init_rx_rx_channel_cfg_3 = [adrv9001_profile_types.adrv9001_RxChannelCfg_t(None)] * 8
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dec_top_0 = adrv9001_profile_types.adrv9001_RxNbDecTop_t(0, 1, 0, 0, 0, 0, 0, 0, 0, 0)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_wb_dec_top_0 = adrv9001_profile_types.adrv9001_RxWbDecTop_t(1, 1, 1, 1, 1, 0)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_dec_top_0 = adrv9001_profile_types.adrv9001_RxDecTop_t(1, 0, 0, 0, 0)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_sinc_h_b_top_gain_comp9_gain_i_0 = [16384] * 6
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_sinc_h_b_top_0 = adrv9001_profile_types.adrv9001_RxSincHbTop_t(
                                              adrv9001_profile_types.adrv9001_RxSincGainMuxOutput_e.ADRV9001_RX_SINC_GAIN_MUX_6_DB, 
                                              adrv9001_profile_types.adrv9001_RxSincMux5Output_e.ADRV9001_RX_SINC_MUX5_OUTPUT_SINC6, 
                                              adrv9001_profile_types.adrv9001_RxHBMuxOutput_e.ADRV9001_RX_HB_MUX_OUTPUT_HB1, 
                                              0, initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_sinc_h_b_top_gain_comp9_gain_i_0, 
                                              [0] * 6)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_rx_wb_nb_comp_p_fir_0 = adrv9001_profile_types.adrv9001_RxWbNbCompPFir_t(
                                                 adrv9001_profile_types.adrv9001_PfirBank_e.ADRV9001_PFIR_BANK_A, 
                                                 adrv9001_profile_types.adrv9001_RxPfirInMuxSel_e.ADRV9001_RP_FIR_IN_MUX_INT_IN, 
                                                 1)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_0 = adrv9001_profile_types.adrv9001_RxNbDemConfig_t(
                                                adrv9001_profile_types.adrv9001_RxDpInFifoConfig_t(0, adrv9001_profile_types.adrv9001_RxDpInFifoMode_e.ADRV9001_DP_IN_FIFO_MODE_DETECTING, 
                                                   adrv9001_profile_types.adrv9001_RxDpInFifoInputSel_e.ADRV9001_DP_IN_FIFO_INPUT_DP_SEL), 
                                                adrv9001_profile_types.adrv9001_RxNbNcoConfig_t(0, adrv9001_profile_types.adrv9001_NcoDpConfig_t(0, 0, 0, 0)), 
                                                initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_rx_wb_nb_comp_p_fir_0, 
                                                adrv9001_profile_types.adrv9001_RxResampConfig_t(0, 0, 0), 
                                                adrv9001_profile_types.adrv9001_RxGsOutMuxSel_e.ADRV9001_GS_OUT_MUX_BYPASS, 
                                                adrv9001_profile_types.adrv9001_RxOutSel_e.ADRV9001_RX_OUT_IQ_SEL, 
                                                adrv9001_profile_types.adrv9001_RxRoundMode_e.ADRV9001_RX_ROUNDMODE_IQ, 
                                                adrv9001_profile_types.adrv9001_RxDpArmSel_e.ADRV9001_DP_SEL)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_0 = adrv9001_profile_types.adrv9001_RxDpProfile_t(
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dec_top_0, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_wb_dec_top_0, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_dec_top_0, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_sinc_h_b_top_0, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_0)
initialize_init_rx_rx_channel_cfg_3_profile_rx_ssi_config_0 = adrv9001_profile_types.adrv9001_SsiConfig_t(
                                            adrv9001_profile_types.adrv9001_SsiType_e.ADRV9001_SSI_TYPE_CMOS, 
                                            adrv9001_profile_types.adrv9001_SsiDataFormat_e.ADRV9001_SSI_FORMAT_16_BIT_I_Q_DATA, 
                                            adrv9001_profile_types.adrv9001_SsiNumLane_e.ADRV9001_SSI_1_LANE, 
                                            adrv9001_profile_types.adrv9001_SsiStrobeType_e.ADRV9001_SSI_SHORT_STROBE, 
                                            0, 0, adrv9001_profile_types.adrv9001_SsiTxRefClockPin_e.ADRV9001_SSI_TX_REF_CLOCK_PIN_DISABLED, 
                                            False, False, False, 0, False, False, False, False, 
                                            False)
initialize_init_rx_rx_channel_cfg_3_profile_0 = adrv9001_profile_types.adrv9001_RxProfile_t(1008000, 1920000, 1920000, 0, False, adrv9001_profile_types.adrv9001_RxSignalType_e.ADRV9001_RX_IQ, 
                                            1, 1, 20000000, 0, 2211840, 40000, 40000, adrv9001_profile_types.adrv9001_ComponentPowerLevel_e.ADRV9001_COMPONENT_POWER_LEVEL_HIGH, 
                                            adrv9001_profile_types.adrv9001_ComponentPowerLevel_e.ADRV9001_COMPONENT_POWER_LEVEL_HIGH, 
                                            1, adrv9001_profile_types.adrv9001_AdcType_e.ADRV9001_ADC_HP, 
                                            adrv9001_profile_types.adrv9001_Adc_LowPower_CalMode_e.ADRV9001_ADC_LOWPOWER_PERIODIC, 
                                            adrv9001_profile_types.adrv9001_RxGainTableType_e.ADRV9001_RX_GAIN_CORRECTION_TABLE, 
                                            initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_0, 
                                            adrv9001_profile_types.adrv9001_RxLnaConfig_t(False, adrv9001_profile_types.adrv9001_GpioAnalogPinNibbleSel_e.ADRV9001_GPIO_ANALOG_PIN_NIBBLE_UNASSIGNED, 
                                              adrv9001_profile_types.adrv9001_ExternalLnaPinSel_e.ADRV9001_EXTERNAL_LNA_PIN_RX1_LOWER_RX2_UPPER, 
                                              0, 0, [0] * 4, 0, 0, adrv9001_profile_types.adrv9001_ExternalLnaType_e.ADRV9001_EXTERNAL_LNA_TYPE_SINGLE), 
                                            initialize_init_rx_rx_channel_cfg_3_profile_rx_ssi_config_0)
initialize_init_rx_rx_channel_cfg_3[0] = adrv9001_profile_types.adrv9001_RxChannelCfg_t(
                                               initialize_init_rx_rx_channel_cfg_3_profile_0)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_rx_wb_nb_comp_p_fir_1 = adrv9001_profile_types.adrv9001_RxWbNbCompPFir_t(
                                                 adrv9001_profile_types.adrv9001_PfirBank_e.ADRV9001_PFIR_BANK_C, 
                                                 adrv9001_profile_types.adrv9001_RxPfirInMuxSel_e.ADRV9001_RP_FIR_IN_MUX_INT_IN, 
                                                 1)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_1 = adrv9001_profile_types.adrv9001_RxNbDemConfig_t(
                                                adrv9001_profile_types.adrv9001_RxDpInFifoConfig_t(0, adrv9001_profile_types.adrv9001_RxDpInFifoMode_e.ADRV9001_DP_IN_FIFO_MODE_DETECTING, 
                                                   adrv9001_profile_types.adrv9001_RxDpInFifoInputSel_e.ADRV9001_DP_IN_FIFO_INPUT_DP_SEL), 
                                                adrv9001_profile_types.adrv9001_RxNbNcoConfig_t(0, adrv9001_profile_types.adrv9001_NcoDpConfig_t(0, 0, 0, 0)), 
                                                initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_rx_wb_nb_comp_p_fir_1, 
                                                adrv9001_profile_types.adrv9001_RxResampConfig_t(0, 0, 0), 
                                                adrv9001_profile_types.adrv9001_RxGsOutMuxSel_e.ADRV9001_GS_OUT_MUX_BYPASS, 
                                                adrv9001_profile_types.adrv9001_RxOutSel_e.ADRV9001_RX_OUT_IQ_SEL, 
                                                adrv9001_profile_types.adrv9001_RxRoundMode_e.ADRV9001_RX_ROUNDMODE_IQ, 
                                                adrv9001_profile_types.adrv9001_RxDpArmSel_e.ADRV9001_DP_SEL)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_1 = adrv9001_profile_types.adrv9001_RxDpProfile_t(
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dec_top_0, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_wb_dec_top_0, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_dec_top_0, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_sinc_h_b_top_0, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_1)
initialize_init_rx_rx_channel_cfg_3_profile_1 = adrv9001_profile_types.adrv9001_RxProfile_t(1008000, 1920000, 1920000, 0, False, adrv9001_profile_types.adrv9001_RxSignalType_e.ADRV9001_RX_IQ, 
                                            1, 1, 20000000, 0, 2211840, 40000, 40000, adrv9001_profile_types.adrv9001_ComponentPowerLevel_e.ADRV9001_COMPONENT_POWER_LEVEL_HIGH, 
                                            adrv9001_profile_types.adrv9001_ComponentPowerLevel_e.ADRV9001_COMPONENT_POWER_LEVEL_HIGH, 
                                            2, adrv9001_profile_types.adrv9001_AdcType_e.ADRV9001_ADC_HP, 
                                            adrv9001_profile_types.adrv9001_Adc_LowPower_CalMode_e.ADRV9001_ADC_LOWPOWER_PERIODIC, 
                                            adrv9001_profile_types.adrv9001_RxGainTableType_e.ADRV9001_RX_GAIN_CORRECTION_TABLE, 
                                            initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_1, 
                                            adrv9001_profile_types.adrv9001_RxLnaConfig_t(False, adrv9001_profile_types.adrv9001_GpioAnalogPinNibbleSel_e.ADRV9001_GPIO_ANALOG_PIN_NIBBLE_UNASSIGNED, 
                                              adrv9001_profile_types.adrv9001_ExternalLnaPinSel_e.ADRV9001_EXTERNAL_LNA_PIN_RX1_LOWER_RX2_UPPER, 
                                              0, 0, [0] * 4, 0, 0, adrv9001_profile_types.adrv9001_ExternalLnaType_e.ADRV9001_EXTERNAL_LNA_TYPE_SINGLE), 
                                            initialize_init_rx_rx_channel_cfg_3_profile_rx_ssi_config_0)
initialize_init_rx_rx_channel_cfg_3[1] = adrv9001_profile_types.adrv9001_RxChannelCfg_t(
                                               initialize_init_rx_rx_channel_cfg_3_profile_1)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_sinc_h_b_top_gain_comp9_gain_i_2 = [16384] * 6
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_sinc_h_b_top_2 = adrv9001_profile_types.adrv9001_RxSincHbTop_t(
                                              adrv9001_profile_types.adrv9001_RxSincGainMuxOutput_e.ADRV9001_RX_SINC_GAIN_MUX_6_DB, 
                                              adrv9001_profile_types.adrv9001_RxSincMux5Output_e.ADRV9001_RX_SINC_MUX5_OUTPUT_ZERO, 
                                              adrv9001_profile_types.adrv9001_RxHBMuxOutput_e.ADRV9001_RX_HB_MUX_OUTPUT_HB1, 
                                              0, initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_sinc_h_b_top_gain_comp9_gain_i_2, 
                                              [0] * 6)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_2 = adrv9001_profile_types.adrv9001_RxNbDemConfig_t(
                                                adrv9001_profile_types.adrv9001_RxDpInFifoConfig_t(0, adrv9001_profile_types.adrv9001_RxDpInFifoMode_e.ADRV9001_DP_IN_FIFO_MODE_DETECTING, 
                                                   adrv9001_profile_types.adrv9001_RxDpInFifoInputSel_e.ADRV9001_DP_IN_FIFO_INPUT_DP_SEL), 
                                                adrv9001_profile_types.adrv9001_RxNbNcoConfig_t(0, adrv9001_profile_types.adrv9001_NcoDpConfig_t(0, 0, 0, 0)), 
                                                adrv9001_profile_types.adrv9001_RxWbNbCompPFir_t(
                                                 adrv9001_profile_types.adrv9001_PfirBank_e.ADRV9001_PFIR_BANK_A, 
                                                 adrv9001_profile_types.adrv9001_RxPfirInMuxSel_e.ADRV9001_RP_FIR_IN_MUX_INT_IN, 
                                                 0), 
                                                adrv9001_profile_types.adrv9001_RxResampConfig_t(0, 0, 0), 
                                                adrv9001_profile_types.adrv9001_RxGsOutMuxSel_e.ADRV9001_GS_OUT_MUX_BYPASS, 
                                                adrv9001_profile_types.adrv9001_RxOutSel_e.ADRV9001_RX_OUT_IQ_SEL, 
                                                adrv9001_profile_types.adrv9001_RxRoundMode_e.ADRV9001_RX_ROUNDMODE_IQ, 
                                                adrv9001_profile_types.adrv9001_RxDpArmSel_e.ADRV9001_DP_SEL)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_2 = adrv9001_profile_types.adrv9001_RxDpProfile_t(
                                              adrv9001_profile_types.adrv9001_RxNbDecTop_t(0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 
                                              adrv9001_profile_types.adrv9001_RxWbDecTop_t(0, 0, 0, 0, 0, 0), 
                                              adrv9001_profile_types.adrv9001_RxDecTop_t(0, 0, 0, 0, 0), 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_sinc_h_b_top_2, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_2)
initialize_init_rx_rx_channel_cfg_3_profile_2 = adrv9001_profile_types.adrv9001_RxProfile_t(12500, 0, 0, 0, False, adrv9001_profile_types.adrv9001_RxSignalType_e.ADRV9001_RX_IQ, 
                                            1, 1, 0, 0, 0, 0, 0, adrv9001_profile_types.adrv9001_ComponentPowerLevel_e.ADRV9001_COMPONENT_POWER_LEVEL_HIGH, 
                                            adrv9001_profile_types.adrv9001_ComponentPowerLevel_e.ADRV9001_COMPONENT_POWER_LEVEL_HIGH, 
                                            0, adrv9001_profile_types.adrv9001_AdcType_e.ADRV9001_ADC_HP, 
                                            adrv9001_profile_types.adrv9001_Adc_LowPower_CalMode_e.ADRV9001_ADC_LOWPOWER_PERIODIC, 
                                            adrv9001_profile_types.adrv9001_RxGainTableType_e.ADRV9001_RX_GAIN_CORRECTION_TABLE, 
                                            initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_2, 
                                            adrv9001_profile_types.adrv9001_RxLnaConfig_t(False, adrv9001_profile_types.adrv9001_GpioAnalogPinNibbleSel_e.ADRV9001_GPIO_ANALOG_PIN_NIBBLE_UNASSIGNED, 
                                              adrv9001_profile_types.adrv9001_ExternalLnaPinSel_e.ADRV9001_EXTERNAL_LNA_PIN_RX1_LOWER_RX2_UPPER, 
                                              0, 0, [0] * 4, 0, 0, adrv9001_profile_types.adrv9001_ExternalLnaType_e.ADRV9001_EXTERNAL_LNA_TYPE_SINGLE), 
                                            adrv9001_profile_types.adrv9001_SsiConfig_t(
                                            adrv9001_profile_types.adrv9001_SsiType_e.ADRV9001_SSI_TYPE_DISABLE, 
                                            adrv9001_profile_types.adrv9001_SsiDataFormat_e.ADRV9001_SSI_FORMAT_2_BIT_SYMBOL_DATA, 
                                            adrv9001_profile_types.adrv9001_SsiNumLane_e.ADRV9001_SSI_1_LANE, 
                                            adrv9001_profile_types.adrv9001_SsiStrobeType_e.ADRV9001_SSI_SHORT_STROBE, 
                                            0, 0, adrv9001_profile_types.adrv9001_SsiTxRefClockPin_e.ADRV9001_SSI_TX_REF_CLOCK_PIN_DISABLED, 
                                            False, False, False, 0, False, False, False, False, 
                                            False))
initialize_init_rx_rx_channel_cfg_3[2] = adrv9001_profile_types.adrv9001_RxChannelCfg_t(
                                               initialize_init_rx_rx_channel_cfg_3_profile_2)
initialize_init_rx_rx_channel_cfg_3[3] = adrv9001_profile_types.adrv9001_RxChannelCfg_t(
                                               initialize_init_rx_rx_channel_cfg_3_profile_2)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_sinc_h_b_top_gain_comp9_gain_i_4 = [16384] * 6
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_sinc_h_b_top_4 = adrv9001_profile_types.adrv9001_RxSincHbTop_t(
                                              adrv9001_profile_types.adrv9001_RxSincGainMuxOutput_e.ADRV9001_RX_SINC_GAIN_MUX_6_DB, 
                                              adrv9001_profile_types.adrv9001_RxSincMux5Output_e.ADRV9001_RX_SINC_MUX5_OUTPUT_SINC6, 
                                              adrv9001_profile_types.adrv9001_RxHBMuxOutput_e.ADRV9001_RX_HB_MUX_OUTPUT_HB2, 
                                              0, initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_sinc_h_b_top_gain_comp9_gain_i_4, 
                                              [0] * 6)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_rx_wb_nb_comp_p_fir_4 = adrv9001_profile_types.adrv9001_RxWbNbCompPFir_t(
                                                 adrv9001_profile_types.adrv9001_PfirBank_e.ADRV9001_PFIR_BANK_B, 
                                                 adrv9001_profile_types.adrv9001_RxPfirInMuxSel_e.ADRV9001_RP_FIR_IN_MUX_INT_IN, 
                                                 0)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_4 = adrv9001_profile_types.adrv9001_RxNbDemConfig_t(
                                                adrv9001_profile_types.adrv9001_RxDpInFifoConfig_t(0, adrv9001_profile_types.adrv9001_RxDpInFifoMode_e.ADRV9001_DP_IN_FIFO_MODE_DETECTING, 
                                                   adrv9001_profile_types.adrv9001_RxDpInFifoInputSel_e.ADRV9001_DP_IN_FIFO_INPUT_DP_SEL), 
                                                adrv9001_profile_types.adrv9001_RxNbNcoConfig_t(0, adrv9001_profile_types.adrv9001_NcoDpConfig_t(0, 0, 0, 0)), 
                                                initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_rx_wb_nb_comp_p_fir_4, 
                                                adrv9001_profile_types.adrv9001_RxResampConfig_t(0, 0, 0), 
                                                adrv9001_profile_types.adrv9001_RxGsOutMuxSel_e.ADRV9001_GS_OUT_MUX_BYPASS, 
                                                adrv9001_profile_types.adrv9001_RxOutSel_e.ADRV9001_RX_OUT_IQ_SEL, 
                                                adrv9001_profile_types.adrv9001_RxRoundMode_e.ADRV9001_RX_ROUNDMODE_IQ, 
                                                adrv9001_profile_types.adrv9001_RxDpArmSel_e.ADRV9001_DP_SEL)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_4 = adrv9001_profile_types.adrv9001_RxDpProfile_t(
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dec_top_0, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_wb_dec_top_0, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_dec_top_0, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_sinc_h_b_top_4, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_4)
initialize_init_rx_rx_channel_cfg_3_profile_4 = adrv9001_profile_types.adrv9001_RxProfile_t(1008000, 1920000, 1920000, 0, False, adrv9001_profile_types.adrv9001_RxSignalType_e.ADRV9001_RX_IQ, 
                                            1, 1, 50000000, 0, 2211840, 100000, 100000, adrv9001_profile_types.adrv9001_ComponentPowerLevel_e.ADRV9001_COMPONENT_POWER_LEVEL_HIGH, 
                                            adrv9001_profile_types.adrv9001_ComponentPowerLevel_e.ADRV9001_COMPONENT_POWER_LEVEL_HIGH, 
                                            64, adrv9001_profile_types.adrv9001_AdcType_e.ADRV9001_ADC_HP, 
                                            adrv9001_profile_types.adrv9001_Adc_LowPower_CalMode_e.ADRV9001_ADC_LOWPOWER_PERIODIC, 
                                            adrv9001_profile_types.adrv9001_RxGainTableType_e.ADRV9001_RX_GAIN_CORRECTION_TABLE, 
                                            initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_4, 
                                            adrv9001_profile_types.adrv9001_RxLnaConfig_t(False, adrv9001_profile_types.adrv9001_GpioAnalogPinNibbleSel_e.ADRV9001_GPIO_ANALOG_PIN_NIBBLE_UNASSIGNED, 
                                              adrv9001_profile_types.adrv9001_ExternalLnaPinSel_e.ADRV9001_EXTERNAL_LNA_PIN_RX1_LOWER_RX2_UPPER, 
                                              0, 0, [0] * 4, 0, 0, adrv9001_profile_types.adrv9001_ExternalLnaType_e.ADRV9001_EXTERNAL_LNA_TYPE_SINGLE), 
                                            initialize_init_rx_rx_channel_cfg_3_profile_rx_ssi_config_0)
initialize_init_rx_rx_channel_cfg_3[4] = adrv9001_profile_types.adrv9001_RxChannelCfg_t(
                                               initialize_init_rx_rx_channel_cfg_3_profile_4)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_rx_wb_nb_comp_p_fir_5 = adrv9001_profile_types.adrv9001_RxWbNbCompPFir_t(
                                                 adrv9001_profile_types.adrv9001_PfirBank_e.ADRV9001_PFIR_BANK_D, 
                                                 adrv9001_profile_types.adrv9001_RxPfirInMuxSel_e.ADRV9001_RP_FIR_IN_MUX_INT_IN, 
                                                 0)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_5 = adrv9001_profile_types.adrv9001_RxNbDemConfig_t(
                                                adrv9001_profile_types.adrv9001_RxDpInFifoConfig_t(0, adrv9001_profile_types.adrv9001_RxDpInFifoMode_e.ADRV9001_DP_IN_FIFO_MODE_DETECTING, 
                                                   adrv9001_profile_types.adrv9001_RxDpInFifoInputSel_e.ADRV9001_DP_IN_FIFO_INPUT_DP_SEL), 
                                                adrv9001_profile_types.adrv9001_RxNbNcoConfig_t(0, adrv9001_profile_types.adrv9001_NcoDpConfig_t(0, 0, 0, 0)), 
                                                initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_rx_wb_nb_comp_p_fir_5, 
                                                adrv9001_profile_types.adrv9001_RxResampConfig_t(0, 0, 0), 
                                                adrv9001_profile_types.adrv9001_RxGsOutMuxSel_e.ADRV9001_GS_OUT_MUX_BYPASS, 
                                                adrv9001_profile_types.adrv9001_RxOutSel_e.ADRV9001_RX_OUT_IQ_SEL, 
                                                adrv9001_profile_types.adrv9001_RxRoundMode_e.ADRV9001_RX_ROUNDMODE_IQ, 
                                                adrv9001_profile_types.adrv9001_RxDpArmSel_e.ADRV9001_DP_SEL)
initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_5 = adrv9001_profile_types.adrv9001_RxDpProfile_t(
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dec_top_0, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_wb_dec_top_0, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_dec_top_0, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_sinc_h_b_top_4, 
                                              initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_rx_nb_dem_5)
initialize_init_rx_rx_channel_cfg_3_profile_5 = adrv9001_profile_types.adrv9001_RxProfile_t(1008000, 1920000, 1920000, 0, False, adrv9001_profile_types.adrv9001_RxSignalType_e.ADRV9001_RX_IQ, 
                                            1, 1, 50000000, 0, 2211840, 100000, 100000, adrv9001_profile_types.adrv9001_ComponentPowerLevel_e.ADRV9001_COMPONENT_POWER_LEVEL_HIGH, 
                                            adrv9001_profile_types.adrv9001_ComponentPowerLevel_e.ADRV9001_COMPONENT_POWER_LEVEL_HIGH, 
                                            128, adrv9001_profile_types.adrv9001_AdcType_e.ADRV9001_ADC_HP, 
                                            adrv9001_profile_types.adrv9001_Adc_LowPower_CalMode_e.ADRV9001_ADC_LOWPOWER_PERIODIC, 
                                            adrv9001_profile_types.adrv9001_RxGainTableType_e.ADRV9001_RX_GAIN_CORRECTION_TABLE, 
                                            initialize_init_rx_rx_channel_cfg_3_profile_rx_dp_profile_5, 
                                            adrv9001_profile_types.adrv9001_RxLnaConfig_t(False, adrv9001_profile_types.adrv9001_GpioAnalogPinNibbleSel_e.ADRV9001_GPIO_ANALOG_PIN_NIBBLE_UNASSIGNED, 
                                              adrv9001_profile_types.adrv9001_ExternalLnaPinSel_e.ADRV9001_EXTERNAL_LNA_PIN_RX1_LOWER_RX2_UPPER, 
                                              0, 0, [0] * 4, 0, 0, adrv9001_profile_types.adrv9001_ExternalLnaType_e.ADRV9001_EXTERNAL_LNA_TYPE_SINGLE), 
                                            initialize_init_rx_rx_channel_cfg_3_profile_rx_ssi_config_0)
initialize_init_rx_rx_channel_cfg_3[5] = adrv9001_profile_types.adrv9001_RxChannelCfg_t(
                                               initialize_init_rx_rx_channel_cfg_3_profile_5)
initialize_init_rx_rx_channel_cfg_3[6] = adrv9001_profile_types.adrv9001_RxChannelCfg_t(
                                               initialize_init_rx_rx_channel_cfg_3_profile_2)
initialize_init_rx_rx_channel_cfg_3[7] = adrv9001_profile_types.adrv9001_RxChannelCfg_t(
                                               initialize_init_rx_rx_channel_cfg_3_profile_2)
initialize_init_rx_3 = adrv9001_profile_types.adrv9001_RxSettings_t(195, initialize_init_rx_rx_channel_cfg_3)
initialize_init_tx_tx_profile_3_tx_dp_profile_tx_pre_proc_0 = adrv9001_profile_types.adrv9001_TxPreProc_t(0, 0, 0, 0, 1, adrv9001_profile_types.adrv9001_TxDpPreProcMode_e.ADRV9001_TX_DP_PREPROC_IQ_DATA_WITH_PFIRS, 
                                            adrv9001_profile_types.adrv9001_PfirBank_e.ADRV9001_PFIR_BANK_A, 
                                            adrv9001_profile_types.adrv9001_PfirBank_e.ADRV9001_PFIR_BANK_B)
initialize_init_tx_tx_profile_3_tx_dp_profile_tx_wb_int_top_0 = adrv9001_profile_types.adrv9001_TxWbIntTop_t(1, 1, 1, 1, 1, 0)
initialize_init_tx_tx_profile_3_tx_dp_profile_tx_nb_int_top_0 = adrv9001_profile_types.adrv9001_TxNbIntTop_t(0, 0, 0, 0, 0, 0, 0, 0, 1)
initialize_init_tx_tx_profile_3_tx_dp_profile_tx_int_top_0 = adrv9001_profile_types.adrv9001_TxIntTop_t(1, 0, 0, 1, 0, 0)
initialize_init_tx_tx_profile_3_tx_dp_profile_tx_int_top_freq_dev_map_0 = adrv9001_profile_types.adrv9001_TxIntTopFreqDevMap_t(0, 0, 0, 0, 0, 1)
initialize_init_tx_tx_profile_3_tx_dp_profile_tx_iqdm_duc_iqdm_nco_0 = adrv9001_profile_types.adrv9001_NcoDpConfig_t(0, 61440000, 0, 0)
initialize_init_tx_tx_profile_3_tx_dp_profile_tx_iqdm_duc_0 = adrv9001_profile_types.adrv9001_TxIqdmDuc_t(
                                            adrv9001_profile_types.adrv9001_TxDpIqDmDucMode_e.ADRV9001_TX_DP_IQDMDUC_MODE0, 
                                            0, 0, 0, 0, initialize_init_tx_tx_profile_3_tx_dp_profile_tx_iqdm_duc_iqdm_nco_0)
initialize_init_tx_tx_profile_3_tx_dp_profile_0 = adrv9001_profile_types.adrv9001_TxDpProfile_t(
                                              initialize_init_tx_tx_profile_3_tx_dp_profile_tx_pre_proc_0, 
                                              initialize_init_tx_tx_profile_3_tx_dp_profile_tx_wb_int_top_0, 
                                              initialize_init_tx_tx_profile_3_tx_dp_profile_tx_nb_int_top_0, 
                                              initialize_init_tx_tx_profile_3_tx_dp_profile_tx_int_top_0, 
                                              initialize_init_tx_tx_profile_3_tx_dp_profile_tx_int_top_freq_dev_map_0, 
                                              initialize_init_tx_tx_profile_3_tx_dp_profile_tx_iqdm_duc_0)
initialize_init_tx_tx_profile_3_tx_ssi_config_0 = adrv9001_profile_types.adrv9001_SsiConfig_t(
                                            adrv9001_profile_types.adrv9001_SsiType_e.ADRV9001_SSI_TYPE_CMOS, 
                                            adrv9001_profile_types.adrv9001_SsiDataFormat_e.ADRV9001_SSI_FORMAT_16_BIT_I_Q_DATA, 
                                            adrv9001_profile_types.adrv9001_SsiNumLane_e.ADRV9001_SSI_1_LANE, 
                                            adrv9001_profile_types.adrv9001_SsiStrobeType_e.ADRV9001_SSI_SHORT_STROBE, 
                                            0, 0, adrv9001_profile_types.adrv9001_SsiTxRefClockPin_e.ADRV9001_SSI_TX_REF_CLOCK_PIN_DCLK_OUT_ENABLED, 
                                            False, False, False, 0, False, False, False, False, 
                                            False)
initialize_init_tx_tx_profile_3_0 = adrv9001_profile_types.adrv9001_TxProfile_t(1008000, 1920000, 1920000, 0, 0, 50000, adrv9001_profile_types.adrv9001_TxSignalType_e.ADRV9001_TX_IQ, 
                                            1, 0, 1000000, 530000, adrv9001_profile_types.adrv9001_ComponentPowerLevel_e.ADRV9001_COMPONENT_POWER_LEVEL_HIGH, 
                                            0, 0, 0, 0, initialize_init_tx_tx_profile_3_tx_dp_profile_0, 
                                            initialize_init_tx_tx_profile_3_tx_ssi_config_0)
initialize_init_tx_tx_profile_3_tx_dp_profile_tx_pre_proc_1 = adrv9001_profile_types.adrv9001_TxPreProc_t(0, 0, 0, 0, 1, adrv9001_profile_types.adrv9001_TxDpPreProcMode_e.ADRV9001_TX_DP_PREPROC_IQ_DATA_WITH_PFIRS, 
                                            adrv9001_profile_types.adrv9001_PfirBank_e.ADRV9001_PFIR_BANK_C, 
                                            adrv9001_profile_types.adrv9001_PfirBank_e.ADRV9001_PFIR_BANK_D)
initialize_init_tx_tx_profile_3_tx_dp_profile_1 = adrv9001_profile_types.adrv9001_TxDpProfile_t(
                                              initialize_init_tx_tx_profile_3_tx_dp_profile_tx_pre_proc_1, 
                                              initialize_init_tx_tx_profile_3_tx_dp_profile_tx_wb_int_top_0, 
                                              initialize_init_tx_tx_profile_3_tx_dp_profile_tx_nb_int_top_0, 
                                              initialize_init_tx_tx_profile_3_tx_dp_profile_tx_int_top_0, 
                                              initialize_init_tx_tx_profile_3_tx_dp_profile_tx_int_top_freq_dev_map_0, 
                                              initialize_init_tx_tx_profile_3_tx_dp_profile_tx_iqdm_duc_0)
initialize_init_tx_tx_profile_3_1 = adrv9001_profile_types.adrv9001_TxProfile_t(1008000, 1920000, 1920000, 0, 0, 50000, adrv9001_profile_types.adrv9001_TxSignalType_e.ADRV9001_TX_IQ, 
                                            1, 0, 1000000, 530000, adrv9001_profile_types.adrv9001_ComponentPowerLevel_e.ADRV9001_COMPONENT_POWER_LEVEL_HIGH, 
                                            0, 0, 0, 0, initialize_init_tx_tx_profile_3_tx_dp_profile_1, 
                                            initialize_init_tx_tx_profile_3_tx_ssi_config_0)
initialize_init_tx_tx_profile_3 = [ initialize_init_tx_tx_profile_3_0, initialize_init_tx_tx_profile_3_1  ]
initialize_init_tx_3 = adrv9001_profile_types.adrv9001_TxSettings_t(12, initialize_init_tx_tx_profile_3)
initialize_init_sys_config_pll_modulus_modulus_3 = [8388593] * 5
initialize_init_sys_config_pll_modulus_dm_modulus_3 = [8388593] * 2
initialize_init_sys_config_pll_modulus_3 = adrv9001_profile_types.adrv9001_pllModulus_t(
                                             initialize_init_sys_config_pll_modulus_modulus_3, 
                                             initialize_init_sys_config_pll_modulus_dm_modulus_3)
initialize_init_sys_config_3 = adrv9001_profile_types.adrv9001_DeviceSysConfig_t(
                                                  adrv9001_profile_types.adrv9001_DuplexMode_e.ADRV9001_TDD_MODE, 
                                                  0, adrv9001_profile_types.adrv9001_NumDynamicProfiles_e.ADRV9001_NUM_DYNAMIC_PROFILES_DISABLED, 
                                                  adrv9001_profile_types.adrv9001_McsMode_e.ADRV9001_MCSMODE_ENABLED_WITH_RFPLL_PHASE, 
                                                  adrv9001_profile_types.adrv9001_SsiType_e.ADRV9001_SSI_TYPE_CMOS, 
                                                  adrv9001_profile_types.adrv9001_AdcType_e.ADRV9001_ADC_HP, 
                                                  380, 0, initialize_init_sys_config_pll_modulus_3, 
                                                  False)
initialize_init_pfir_buffer_pfir_rx_wb_nb_ch_filter_coeff_a_coefficients_3 = [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -392, -228, 1164, -426, -2275, 3118, 1517, -7492, 4673, 8616, -16569, 2081, 24816, -27732, -11318, 53353, -35059, -44826, 94798, -27039, -110096, 145573, 15827, -224287, 197850, 132551, -432387, 241249, 465740, -1004873, 265939, 4480229, 4480229, 265939, -1004873, 465740, 241249, -432387, 132551, 197850, -224287, 15827, 145573, -110096, -27039, 94798, -44826, -35059, 53353, -11318, -27732, 24816, 2081, -16569, 8616, 4673, -7492, 1517, 3118, -2275, -426, 1164, -228, -392, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0  ]
initialize_init_pfir_buffer_pfir_rx_wb_nb_ch_filter_coeff_a_3 = adrv9001_profile_types.adrv9001_PfirWbNbBuffer_t(128, adrv9001_profile_types.adrv9001_PfirSymmetric_e.ADRV9001_PFIR_COEF_NON_SYMMETRIC, 
                                                 adrv9001_profile_types.adrv9001_PfirNumTaps_e.ADRV9001_PFIR_128_TAPS | adrv9001_profile_types.adrv9001_PfirNumTaps_e.ADRV9001_PFIR_TAPS_MAX_ID, 
                                                 adrv9001_profile_types.adrv9001_PfirGain_e.ADRV9001_PFIR_GAIN_ZERO_DB, 
                                                 initialize_init_pfir_buffer_pfir_rx_wb_nb_ch_filter_coeff_a_coefficients_3)
initialize_init_pfir_buffer_pfir_rx_wb_nb_ch_filter_coeff_b_coefficients_3 = [0] * 128
initialize_init_pfir_buffer_pfir_rx_wb_nb_ch_filter_coeff_b_coefficients_3[63] = 8388608
initialize_init_pfir_buffer_pfir_rx_wb_nb_ch_filter_coeff_b_3 = adrv9001_profile_types.adrv9001_PfirWbNbBuffer_t(128, adrv9001_profile_types.adrv9001_PfirSymmetric_e.ADRV9001_PFIR_COEF_NON_SYMMETRIC, 
                                                 adrv9001_profile_types.adrv9001_PfirNumTaps_e.ADRV9001_PFIR_128_TAPS | adrv9001_profile_types.adrv9001_PfirNumTaps_e.ADRV9001_PFIR_TAPS_MAX_ID, 
                                                 adrv9001_profile_types.adrv9001_PfirGain_e.ADRV9001_PFIR_GAIN_ZERO_DB, 
                                                 initialize_init_pfir_buffer_pfir_rx_wb_nb_ch_filter_coeff_b_coefficients_3)
initialize_init_pfir_buffer_pfir_tx_wb_nb_pul_shp_coeff_a_3 = adrv9001_profile_types.adrv9001_PfirWbNbBuffer_t(128, adrv9001_profile_types.adrv9001_PfirSymmetric_e.ADRV9001_PFIR_COEF_NON_SYMMETRIC, 
                                                 adrv9001_profile_types.adrv9001_PfirNumTaps_e.ADRV9001_PFIR_128_TAPS | adrv9001_profile_types.adrv9001_PfirNumTaps_e.ADRV9001_PFIR_TAPS_MAX_ID, 
                                                 adrv9001_profile_types.adrv9001_PfirGain_e.ADRV9001_PFIR_GAIN_ZERO_DB, 
                                                 [0] * 128)
initialize_init_pfir_buffer_pfir_rx_nb_pul_shp_val_coefficients_3 = [0] * 128
initialize_init_pfir_buffer_pfir_rx_nb_pul_shp_val_coefficients_3[63] = 8388608
initialize_init_pfir_buffer_pfir_rx_nb_pul_shp_val_3 = adrv9001_profile_types.adrv9001_PfirPulseBuffer_t(128, adrv9001_profile_types.adrv9001_PfirSymmetric_e.ADRV9001_PFIR_COEF_NON_SYMMETRIC, 
                                                  128, adrv9001_profile_types.adrv9001_PfirGain_e.ADRV9001_PFIR_GAIN_ZERO_DB, 
                                                  initialize_init_pfir_buffer_pfir_rx_nb_pul_shp_val_coefficients_3)
initialize_init_pfir_buffer_pfir_rx_nb_pul_shp_3 = [initialize_init_pfir_buffer_pfir_rx_nb_pul_shp_val_3] * 2
initialize_init_pfir_buffer_pfir_rx_mag_low_tia_low_s_r_hp_val_coefficients_3 = [ -12, 83, -293, 734, -1489, 2594, -3965, 5403, -6516, 5868, 27957, 5868, -6516, 5403, -3965, 2594, -1489, 734, -293, 83, -12  ]
initialize_init_pfir_buffer_pfir_rx_mag_low_tia_low_s_r_hp_val_3 = adrv9001_profile_types.adrv9001_PfirMag21Buffer_t(21, initialize_init_pfir_buffer_pfir_rx_mag_low_tia_low_s_r_hp_val_coefficients_3)
initialize_init_pfir_buffer_pfir_rx_mag_low_tia_low_s_r_hp_3 = [initialize_init_pfir_buffer_pfir_rx_mag_low_tia_low_s_r_hp_val_3] * 2
initialize_init_pfir_buffer_pfir_rx_mag_low_tia_high_s_r_hp_val_coefficients_3 = [ -62, 194, 80, -829, 201, 1857, -179, -4602, -1259, 11431, 19102, 11431, -1259, -4602, -179, 1857, 201, -829, 80, 194, -62  ]
initialize_init_pfir_buffer_pfir_rx_mag_low_tia_high_s_r_hp_val_3 = adrv9001_profile_types.adrv9001_PfirMag21Buffer_t(21, initialize_init_pfir_buffer_pfir_rx_mag_low_tia_high_s_r_hp_val_coefficients_3)
initialize_init_pfir_buffer_pfir_rx_mag_low_tia_high_s_r_hp_3 = [initialize_init_pfir_buffer_pfir_rx_mag_low_tia_high_s_r_hp_val_3] * 2
initialize_init_pfir_buffer_pfir_rx_mag_high_tia_high_s_r_hp_val_coefficients_3 = [ 39, -229, 714, -1485, 2134, -1844, -219, 4147, -8514, 8496, 26292, 8496, -8514, 4147, -219, -1844, 2134, -1485, 714, -229, 39  ]
initialize_init_pfir_buffer_pfir_rx_mag_high_tia_high_s_r_hp_val_3 = adrv9001_profile_types.adrv9001_PfirMag21Buffer_t(21, initialize_init_pfir_buffer_pfir_rx_mag_high_tia_high_s_r_hp_val_coefficients_3)
initialize_init_pfir_buffer_pfir_rx_mag_high_tia_high_s_r_hp_3 = [initialize_init_pfir_buffer_pfir_rx_mag_high_tia_high_s_r_hp_val_3] * 2
initialize_init_pfir_buffer_pfir_rx_mag_low_tia_low_s_r_lp_val_coefficients_3 = [ -12, 83, -293, 733, -1488, 2593, -3963, 5401, -6514, 5870, 27953, 5870, -6514, 5401, -3963, 2593, -1488, 733, -293, 83, -12  ]
initialize_init_pfir_buffer_pfir_rx_mag_low_tia_low_s_r_lp_val_3 = adrv9001_profile_types.adrv9001_PfirMag21Buffer_t(21, initialize_init_pfir_buffer_pfir_rx_mag_low_tia_low_s_r_lp_val_coefficients_3)
initialize_init_pfir_buffer_pfir_rx_mag_low_tia_low_s_r_lp_3 = [initialize_init_pfir_buffer_pfir_rx_mag_low_tia_low_s_r_lp_val_3] * 2
initialize_init_pfir_buffer_pfir_rx_mag_low_tia_high_s_r_lp_val_coefficients_3 = [ -62, 194, 80, -828, 201, 1855, -180, -4597, -1254, 11428, 19093, 11428, -1254, -4597, -180, 1855, 201, -828, 80, 194, -62  ]
initialize_init_pfir_buffer_pfir_rx_mag_low_tia_high_s_r_lp_val_3 = adrv9001_profile_types.adrv9001_PfirMag21Buffer_t(21, initialize_init_pfir_buffer_pfir_rx_mag_low_tia_high_s_r_lp_val_coefficients_3)
initialize_init_pfir_buffer_pfir_rx_mag_low_tia_high_s_r_lp_3 = [initialize_init_pfir_buffer_pfir_rx_mag_low_tia_high_s_r_lp_val_3] * 2
initialize_init_pfir_buffer_pfir_rx_mag_high_tia_high_s_r_lp_val_coefficients_3 = [ 39, -229, 712, -1481, 2128, -1841, -215, 4131, -8490, 8497, 26266, 8497, -8490, 4131, -215, -1841, 2128, -1481, 712, -229, 39  ]
initialize_init_pfir_buffer_pfir_rx_mag_high_tia_high_s_r_lp_val_3 = adrv9001_profile_types.adrv9001_PfirMag21Buffer_t(21, initialize_init_pfir_buffer_pfir_rx_mag_high_tia_high_s_r_lp_val_coefficients_3)
initialize_init_pfir_buffer_pfir_rx_mag_high_tia_high_s_r_lp_3 = [initialize_init_pfir_buffer_pfir_rx_mag_high_tia_high_s_r_lp_val_3] * 2
initialize_init_pfir_buffer_pfir_tx_mag_comp1_coefficients_3 = [ 69, -384, 1125, -2089, 2300, -165, -5248, 12368, -13473, 4864, 34039, 4864, -13473, 12368, -5248, -165, 2300, -2089, 1125, -384, 69  ]
initialize_init_pfir_buffer_pfir_tx_mag_comp1_3 = adrv9001_profile_types.adrv9001_PfirMag21Buffer_t(21, initialize_init_pfir_buffer_pfir_tx_mag_comp1_coefficients_3)
initialize_init_pfir_buffer_pfir_tx_mag_comp_nb_val_3 = adrv9001_profile_types.adrv9001_PfirMag13Buffer_t(13, [0] * 13)
initialize_init_pfir_buffer_pfir_tx_mag_comp_nb_3 = [initialize_init_pfir_buffer_pfir_tx_mag_comp_nb_val_3] * 2
initialize_init_pfir_buffer_pfir_rx_mag_comp_nb_3 = [initialize_init_pfir_buffer_pfir_tx_mag_comp_nb_val_3] * 2
initialize_init_pfir_buffer_3 = adrv9001_profile_types.adrv9001_PfirBuffer_t(
                                             initialize_init_pfir_buffer_pfir_rx_wb_nb_ch_filter_coeff_a_3, 
                                             initialize_init_pfir_buffer_pfir_rx_wb_nb_ch_filter_coeff_b_3, 
                                             initialize_init_pfir_buffer_pfir_rx_wb_nb_ch_filter_coeff_a_3, 
                                             initialize_init_pfir_buffer_pfir_rx_wb_nb_ch_filter_coeff_b_3, 
                                             initialize_init_pfir_buffer_pfir_tx_wb_nb_pul_shp_coeff_a_3, 
                                             initialize_init_pfir_buffer_pfir_tx_wb_nb_pul_shp_coeff_a_3, 
                                             initialize_init_pfir_buffer_pfir_tx_wb_nb_pul_shp_coeff_a_3, 
                                             initialize_init_pfir_buffer_pfir_tx_wb_nb_pul_shp_coeff_a_3, 
                                             initialize_init_pfir_buffer_pfir_rx_nb_pul_shp_3, 
                                             initialize_init_pfir_buffer_pfir_rx_mag_low_tia_low_s_r_hp_3, 
                                             initialize_init_pfir_buffer_pfir_rx_mag_low_tia_high_s_r_hp_3, 
                                             initialize_init_pfir_buffer_pfir_rx_mag_high_tia_high_s_r_hp_3, 
                                             initialize_init_pfir_buffer_pfir_rx_mag_low_tia_low_s_r_lp_3, 
                                             initialize_init_pfir_buffer_pfir_rx_mag_low_tia_high_s_r_lp_3, 
                                             initialize_init_pfir_buffer_pfir_rx_mag_high_tia_high_s_r_lp_3, 
                                             initialize_init_pfir_buffer_pfir_tx_mag_comp1_3, 
                                             initialize_init_pfir_buffer_pfir_tx_mag_comp1_3, 
                                             initialize_init_pfir_buffer_pfir_tx_mag_comp_nb_3, 
                                             initialize_init_pfir_buffer_pfir_rx_mag_comp_nb_3)
initialize_init_3 = adrv9001_profile_types.adrv9001_Init_t(initialize_init_clocks_3, initialize_init_rx_3, 
                                       initialize_init_tx_3, initialize_init_sys_config_3, 
                                       initialize_init_pfir_buffer_3)
