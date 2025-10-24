<img width="728" height="329" alt="image" src="https://github.com/user-attachments/assets/a306beef-272a-49c9-9222-7dce3c816ba9" /><img width="2017" height="947" alt="image" src="https://github.com/user-attachments/assets/14e84486-4e1d-404b-ae1d-797ecf370ae8" />| 文件 / 文件夹                  | 说明                                    |
| ------------------------- | ------------------------------------- |
| `main.py`                 | 主入口，命令行参数控制 synthetic / historical 模式 |
| `config.py`               | 全局配置参数                                |
| `data/synthetic_data.py`  | 合成价格序列生成                              |
| `data/historical_data.py` | 真实历史行情下载（基于 yfinance）                 |
| `core/fourier_tools.py`   | FFT 平滑、周期分析、滑动频率提取                    |
| `core/indicators.py`      | ATR 及其他指标                             |
| `core/backtest_engine.py` | 回测逻辑（信号、止盈止损、仓位管理）                    |
| `utils/plotting.py`       | 绘图模块（四张图）                             |
| `utils/io_utils.py`       | 保存结果、生成日志                             |
| `run/run_synthetic.py`    | 合成数据回测执行脚本                            |
| `run/run_historical.py`   | 历史行情回测执行脚本                            |
| `ftt_outputs/`            | 输出日志、图表、CSV 文件的目录                     |


![Uploading image.png…]()
