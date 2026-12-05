# مكتبة pyvisa_sim للغة APL

مكتبة pyvisa_sim للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyvisa_sim`.

## التثبيت

```
عمار مكتبة تحميل pyvisa_sim
```

أو من داخل مشروعك:

```apl
استورد pyvisa_sim
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyvisa_sim`، فلازم تكون متسطبة:

```
pip install PyVISA-sim
```

## الكلمات اللي بتضيفها

**111 عنصراً عربياً** (الدوال: 109، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيفيسا_سيم_بارسير_بارس_ريساورك` | `pyvisa_sim.parser.parse_resource` | دالة |
| `بيفيسا_سيم_بارسير_بارس_ملف` | `pyvisa_sim.parser.parse_file` | دالة |
| `بيفيسا_سيم_بارسير_جلب_باسيس` | `pyvisa_sim.parser.get_bases` | دالة |
| `بيفيسا_سيم_بارسير_جلب_تشانيل` | `pyvisa_sim.parser.get_channel` | دالة |
| `بيفيسا_سيم_بارسير_جلب_ديفيسيس` | `pyvisa_sim.parser.get_devices` | دالة |
| `بيفيسا_سيم_بارسير_جلب_ديفيك` | `pyvisa_sim.parser.get_device` | دالة |
| `بيفيسا_سيم_بارسير_حدّث_كومبونينت` | `pyvisa_sim.parser.update_component` | دالة |
| `بيفيسا_سيم_بارسير_سيمبل_تشينماب` | `pyvisa_sim.parser.SimpleChainmap` | دالة |
| `بيفيسا_سيم_بارسير_لودير` | `pyvisa_sim.parser.Loader` | دالة |
| `بيفيسا_سيم_بارسير_لودير_جلب_ديفيك_قاموس` | `pyvisa_sim.parser.Loader.get_device_dict` | دالة |
| `بيفيسا_سيم_بارسير_لودير_حمّل` | `pyvisa_sim.parser.Loader.load` | دالة |
| `بيفيسا_سيم_تشانيلس_تش_قاموس` | `pyvisa_sim.channels.ChDict` | دالة |
| `بيفيسا_سيم_تشانيلس_تشانيل_بروبيرتي` | `pyvisa_sim.channels.ChannelProperty` | دالة |
| `بيفيسا_سيم_تشانيلس_تشانيل_بروبيرتي_جلب_قيمة` | `pyvisa_sim.channels.ChannelProperty.get_value` | دالة |
| `بيفيسا_سيم_تشانيلس_تشانيل_بروبيرتي_ضبط_قيمة` | `pyvisa_sim.channels.ChannelProperty.set_value` | دالة |
| `بيفيسا_سيم_تشانيلس_تشانيل_بروبيرتي_ينيت_قيمة` | `pyvisa_sim.channels.ChannelProperty.init_value` | دالة |
| `بيفيسا_سيم_تشانيلس_تشانيلس` | `pyvisa_sim.channels.Channels` | دالة |
| `بيفيسا_سيم_تشانيلس_تشانيلس_أضف_بروبيرتي` | `pyvisa_sim.channels.Channels.add_property` | دالة |
| `بيفيسا_سيم_تشانيلس_تشانيلس_أضف_ديالوجوي` | `pyvisa_sim.channels.Channels.add_dialogue` | دالة |
| `بيفيسا_سيم_تشانيلس_تشانيلس_طابق` | `pyvisa_sim.channels.Channels.match` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_بارسير_تيست_جلب_تريبليت` | `pyvisa_sim.testsuite.test_parser.test_get_triplet` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_بارسير_تيست_جلب_تريبليت_ريكويريس_كويري_مفتاح` | `pyvisa_sim.testsuite.test_parser.test_get_triplet_requires_query_key` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_بارسير_تيست_جلب_زوج` | `pyvisa_sim.testsuite.test_parser.test_get_pair` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_بارسير_تيست_جلب_زوج_ريكويريس_كويري_مفتاح` | `pyvisa_sim.testsuite.test_parser.test_get_pair_requires_query_key` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_تشانيل_اسيرت_ينسترومينت_ريسبونس` | `pyvisa_sim.testsuite.test_channel.assert_instrument_response` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_تشانيل_تيست_ينسترومينت_ويث_تشانيل_بريسيليكتيون` | `pyvisa_sim.testsuite.test_channel.test_instrument_with_channel_preselection` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_تشانيل_تيست_ينسترومينت_ويث_ينلين_سيليكتيون` | `pyvisa_sim.testsuite.test_channel.test_instrument_with_inline_selection` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_سيريال_تيست_سيريال_اكتب_ويث_تيرميناتيون_آخر_بيت` | `pyvisa_sim.testsuite.test_serial.test_serial_write_with_termination_last_bit` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_كل_اسيرت_ينسترومينت_ريسبونس` | `pyvisa_sim.testsuite.test_all.assert_instrument_response` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_كل_تيست_ديفيك_اكتب_تسجيل` | `pyvisa_sim.testsuite.test_all.test_device_write_logging` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_كل_تيست_قائمة` | `pyvisa_sim.testsuite.test_all.test_list` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_كل_تيست_مولتيبل_اوتبوتس` | `pyvisa_sim.testsuite.test_all.test_multiple_outputs` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_كل_تيست_ينسترومينت_عند_ينفاليد_قيم` | `pyvisa_sim.testsuite.test_all.test_instrument_on_invalid_values` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_كل_تيست_ينسترومينت_فور_خطأ_حالة` | `pyvisa_sim.testsuite.test_all.test_instrument_for_error_state` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_كل_تيست_ينسترومينتس` | `pyvisa_sim.testsuite.test_all.test_instruments` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_كل_تيست_ينسترومينتس_عند_ينفاليد_كوماند` | `pyvisa_sim.testsuite.test_all.test_instruments_on_invalid_command` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_كل_تيست_ينسترومينتس_ويث_تيمياوتس` | `pyvisa_sim.testsuite.test_all.test_instruments_with_timeouts` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_كومون_تيست_إنشاء_بيتماسك` | `pyvisa_sim.testsuite.test_common.test_create_bitmask` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_كومون_تيست_تكرار_بايتات` | `pyvisa_sim.testsuite.test_common.test_iter_bytes` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_كومون_تيست_تكرار_بايتات_ريسيس_عند_باد_بيانات_بيتس` | `pyvisa_sim.testsuite.test_common.test_iter_bytes_raises_on_bad_data_bits` | دالة |
| `بيفيسا_سيم_تيستسويت_تيست_كومون_تيست_تكرار_بايتات_ويث_سيند_نهاية_ريكويريس_بيانات_بيتس` | `pyvisa_sim.testsuite.test_common.test_iter_bytes_with_send_end_requires_data_bits` | دالة |
| `بيفيسا_سيم_ديفيسيس_خطأ_كويوي` | `pyvisa_sim.devices.ErrorQueue` | دالة |
| `بيفيسا_سيم_ديفيسيس_خطأ_كويوي_ألحق` | `pyvisa_sim.devices.ErrorQueue.append` | دالة |
| `بيفيسا_سيم_ديفيسيس_خطأ_كويوي_امسح` | `pyvisa_sim.devices.ErrorQueue.clear` | دالة |
| `بيفيسا_سيم_ديفيسيس_ديفيسيس` | `pyvisa_sim.devices.Devices` | دالة |
| `بيفيسا_سيم_ديفيسيس_ديفيسيس_أضف_ديفيك` | `pyvisa_sim.devices.Devices.add_device` | دالة |
| `بيفيسا_سيم_ديفيسيس_ديفيسيس_قائمة_ريساورسيس` | `pyvisa_sim.devices.Devices.list_resources` | دالة |
| `بيفيسا_سيم_ديفيسيس_ديفيك` | `pyvisa_sim.devices.Device` | دالة |
| `بيفيسا_سيم_ديفيسيس_ديفيك_أضف_تشانيلس` | `pyvisa_sim.devices.Device.add_channels` | دالة |
| `بيفيسا_سيم_ديفيسيس_ديفيك_أضف_خطأ_هاندلير` | `pyvisa_sim.devices.Device.add_error_handler` | دالة |
| `بيفيسا_سيم_ديفيسيس_ديفيك_أضف_يوم` | `pyvisa_sim.devices.Device.add_eom` | دالة |
| `بيفيسا_سيم_ديفيسيس_ديفيك_اقرأ` | `pyvisa_sim.devices.Device.read` | دالة |
| `بيفيسا_سيم_ديفيسيس_ديفيك_اكتب` | `pyvisa_sim.devices.Device.write` | دالة |
| `بيفيسا_سيم_ديفيسيس_ديفيك_خطأ_ريسبونس` | `pyvisa_sim.devices.Device.error_response` | دالة |
| `بيفيسا_سيم_ديفيسيس_ستاتوس_ريجيستير` | `pyvisa_sim.devices.StatusRegister` | دالة |
| `بيفيسا_سيم_ديفيسيس_ستاتوس_ريجيستير_امسح` | `pyvisa_sim.devices.StatusRegister.clear` | دالة |
| `بيفيسا_سيم_ديفيسيس_ستاتوس_ريجيستير_ضبط` | `pyvisa_sim.devices.StatusRegister.set` | دالة |
| `بيفيسا_سيم_ديفيسيس_ستاتوس_ريجيستير_مفاتيح` | `pyvisa_sim.devices.StatusRegister.keys` | دالة |
| `بيفيسا_سيم_سيسيونس_تكبيب_TCPIP_سوكيت_سيسيون` | `pyvisa_sim.sessions.tcpip.TCPIPSocketSession` | دالة |
| `بيفيسا_سيم_سيسيونس_تكبيب_TCPIP_سوكيت_سيسيون_بعد_بارسينج` | `pyvisa_sim.sessions.tcpip.TCPIPSocketSession.after_parsing` | دالة |
| `بيفيسا_سيم_سيسيونس_تكبيب_TCPIP_ينسترومينت_سيسيون` | `pyvisa_sim.sessions.tcpip.TCPIPInstrumentSession` | دالة |
| `بيفيسا_سيم_سيسيونس_تكبيب_TCPIP_ينسترومينت_سيسيون_بعد_بارسينج` | `pyvisa_sim.sessions.tcpip.TCPIPInstrumentSession.after_parsing` | دالة |
| `بيفيسا_سيم_سيسيونس_تكبيب_أساس_TCPIP_سيسيون` | `pyvisa_sim.sessions.tcpip.BaseTCPIPSession` | دالة |
| `بيفيسا_سيم_سيسيونس_جبيب_GPIB_ينسترومينت_سيسيون` | `pyvisa_sim.sessions.gpib.GPIBInstrumentSession` | دالة |
| `بيفيسا_سيم_سيسيونس_جبيب_GPIB_ينسترومينت_سيسيون_بعد_بارسينج` | `pyvisa_sim.sessions.gpib.GPIBInstrumentSession.after_parsing` | دالة |
| `بيفيسا_سيم_سيسيونس_سيريال_سيريال_ينسترومينت_سيسيون` | `pyvisa_sim.sessions.serial.SerialInstrumentSession` | دالة |
| `بيفيسا_سيم_سيسيونس_سيريال_سيريال_ينسترومينت_سيسيون_اكتب` | `pyvisa_sim.sessions.serial.SerialInstrumentSession.write` | دالة |
| `بيفيسا_سيم_سيسيونس_سيريال_سيريال_ينسترومينت_سيسيون_بعد_بارسينج` | `pyvisa_sim.sessions.serial.SerialInstrumentSession.after_parsing` | دالة |
| `بيفيسا_سيم_سيسيونس_سيسيون_سيسيون` | `pyvisa_sim.sessions.session.Session` | دالة |
| `بيفيسا_سيم_سيسيونس_سيسيون_سيسيون_بعد_بارسينج` | `pyvisa_sim.sessions.session.Session.after_parsing` | دالة |
| `بيفيسا_سيم_سيسيونس_سيسيون_سيسيون_جلب_اتريبوت` | `pyvisa_sim.sessions.session.Session.get_attribute` | دالة |
| `بيفيسا_سيم_سيسيونس_سيسيون_سيسيون_جلب_سيسيون_كلاس` | `pyvisa_sim.sessions.session.Session.get_session_class` | دالة |
| `بيفيسا_سيم_سيسيونس_سيسيون_سيسيون_ريجيستير` | `pyvisa_sim.sessions.session.Session.register` | دالة |
| `بيفيسا_سيم_سيسيونس_سيسيون_سيسيون_ضبط_اتريبوت` | `pyvisa_sim.sessions.session.Session.set_attribute` | دالة |
| `بيفيسا_سيم_سيسيونس_سيسيون_ميساج_باسيد_سيسيون` | `pyvisa_sim.sessions.session.MessageBasedSession` | دالة |
| `بيفيسا_سيم_سيسيونس_سيسيون_ميساج_باسيد_سيسيون_اقرأ` | `pyvisa_sim.sessions.session.MessageBasedSession.read` | دالة |
| `بيفيسا_سيم_سيسيونس_سيسيون_ميساج_باسيد_سيسيون_اكتب` | `pyvisa_sim.sessions.session.MessageBasedSession.write` | دالة |
| `بيفيسا_سيم_سيسيونس_وسب_USB_راو_سيسيون` | `pyvisa_sim.sessions.usb.USBRawSession` | دالة |
| `بيفيسا_سيم_سيسيونس_وسب_USB_ينسترومينت_سيسيون` | `pyvisa_sim.sessions.usb.USBInstrumentSession` | دالة |
| `بيفيسا_سيم_سيسيونس_وسب_أساس_USB_سيسيون` | `pyvisa_sim.sessions.usb.BaseUSBSession` | دالة |
| `بيفيسا_سيم_سيسيونس_وسب_أساس_USB_سيسيون_بعد_بارسينج` | `pyvisa_sim.sessions.usb.BaseUSBSession.after_parsing` | دالة |
| `بيفيسا_سيم_كومبونينت_إلى_بايتات` | `pyvisa_sim.component.to_bytes` | دالة |
| `بيفيسا_سيم_كومبونينت_بروبيرتي` | `pyvisa_sim.component.Property` | دالة |
| `بيفيسا_سيم_كومبونينت_بروبيرتي_جلب_قيمة` | `pyvisa_sim.component.Property.get_value` | دالة |
| `بيفيسا_سيم_كومبونينت_بروبيرتي_ضبط_قيمة` | `pyvisa_sim.component.Property.set_value` | دالة |
| `بيفيسا_سيم_كومبونينت_بروبيرتي_فاليدات_قيمة` | `pyvisa_sim.component.Property.validate_value` | دالة |
| `بيفيسا_سيم_كومبونينت_بروبيرتي_ينيت_قيمة` | `pyvisa_sim.component.Property.init_value` | دالة |
| `بيفيسا_سيم_كومبونينت_ريسبونسيس` | `pyvisa_sim.component.Responses` | دالة |
| `بيفيسا_سيم_كومبونينت_سبيكس` | `pyvisa_sim.component.Specs` | دالة |
| `بيفيسا_سيم_كومبونينت_عشوائي_ريسبونس` | `pyvisa_sim.component.random_response` | دالة |
| `بيفيسا_سيم_كومبونينت_كومبونينت` | `pyvisa_sim.component.Component` | دالة |
| `بيفيسا_سيم_كومبونينت_كومبونينت_أضف_بروبيرتي` | `pyvisa_sim.component.Component.add_property` | دالة |
| `بيفيسا_سيم_كومبونينت_كومبونينت_أضف_ديالوجوي` | `pyvisa_sim.component.Component.add_dialogue` | دالة |
| `بيفيسا_سيم_كومبونينت_كومبونينت_طابق` | `pyvisa_sim.component.Component.match` | دالة |
| `بيفيسا_سيم_كومون_تكرار_بايتات` | `pyvisa_sim.common.iter_bytes` | دالة |
| `بيفيسا_سيم_كومون_صحيح_إلى_بيت` | `pyvisa_sim.common.int_to_byte` | دالة |
| `بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري` | `pyvisa_sim.highlevel.SimVisaLibrary` | دالة |
| `بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_أغلق` | `pyvisa_sim.highlevel.SimVisaLibrary.close` | دالة |
| `بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_افتح` | `pyvisa_sim.highlevel.SimVisaLibrary.open` | دالة |
| `بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_افتح_افتراضي_ريساورك_ماناجير` | `pyvisa_sim.highlevel.SimVisaLibrary.open_default_resource_manager` | دالة |
| `بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_اقرأ` | `pyvisa_sim.highlevel.SimVisaLibrary.read` | دالة |
| `بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_اكتب` | `pyvisa_sim.highlevel.SimVisaLibrary.write` | دالة |
| `بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_تجاهل_يفينتس` | `pyvisa_sim.highlevel.SimVisaLibrary.discard_events` | دالة |
| `بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_جلب_اتريبوت` | `pyvisa_sim.highlevel.SimVisaLibrary.get_attribute` | دالة |
| `بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_جلب_ديبوج_معلومات` | `pyvisa_sim.highlevel.SimVisaLibrary.get_debug_info` | دالة |
| `بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_جلب_ليبراري_باثس` | `pyvisa_sim.highlevel.SimVisaLibrary.get_library_paths` | دالة |
| `بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_ديسابل_يفينت` | `pyvisa_sim.highlevel.SimVisaLibrary.disable_event` | دالة |
| `بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_ضبط_اتريبوت` | `pyvisa_sim.highlevel.SimVisaLibrary.set_attribute` | دالة |
| `بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_قائمة_ريساورسيس` | `pyvisa_sim.highlevel.SimVisaLibrary.list_resources` | دالة |
| `بيفيسا_سيم_بارسير_SPEC_فيرسيون` | `pyvisa_sim.parser.SPEC_VERSION` | ثابت |
| `بيفيسا_سيم_تشانيلس_TYPE_تشيكينج` | `pyvisa_sim.channels.TYPE_CHECKING` | ثابت |
