
import adi
import numpy as np

# Connect to PlutoSDR
sdr = adi.Pluto()

# Set sample rate and frequency
sample_rate = 30e6  # 20MHz sample rate
frequency = 24006  # 900MHz frequency default freq. in TES
sdr.sample_rate = int(sample_rate)
sdr.rx_lo_freq = int(frequency)
sdr.tx_lo_freq = int(frequency)

# Set DDS mode with frequency 10MHz and scale -3dBFS
sdr.dds_single_tone_0_freq = int(4000000)  # 10MHz
sdr.dds_single_tone_0_scale = -85  # -3dBFS

# Set attenuation
sdr.tx_hardwaregain_chan0 = -85  # 10dB attenuation

sdr.tx_enabled_channels = []
# Start transmit stream
sdr.tx_enabled = False

