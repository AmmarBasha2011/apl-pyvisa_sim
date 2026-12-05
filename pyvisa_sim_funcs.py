"""مولّد تلقائياً — مكتبة pyvisa_sim لـ APL.

مكتبة pyvisa_sim للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyvisa_sim، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYVISA_SIM_FUNCS = {
    "بيفيسا_سيم_بارسير_بارس_ريساورك": "pyvisa_sim.parser.parse_resource",
    "بيفيسا_سيم_بارسير_بارس_ملف": "pyvisa_sim.parser.parse_file",
    "بيفيسا_سيم_بارسير_جلب_باسيس": "pyvisa_sim.parser.get_bases",
    "بيفيسا_سيم_بارسير_جلب_تشانيل": "pyvisa_sim.parser.get_channel",
    "بيفيسا_سيم_بارسير_جلب_ديفيسيس": "pyvisa_sim.parser.get_devices",
    "بيفيسا_سيم_بارسير_جلب_ديفيك": "pyvisa_sim.parser.get_device",
    "بيفيسا_سيم_بارسير_حدّث_كومبونينت": "pyvisa_sim.parser.update_component",
    "بيفيسا_سيم_بارسير_سيمبل_تشينماب": "pyvisa_sim.parser.SimpleChainmap",
    "بيفيسا_سيم_بارسير_لودير": "pyvisa_sim.parser.Loader",
    "بيفيسا_سيم_بارسير_لودير_جلب_ديفيك_قاموس": "pyvisa_sim.parser.Loader.get_device_dict",
    "بيفيسا_سيم_بارسير_لودير_حمّل": "pyvisa_sim.parser.Loader.load",
    "بيفيسا_سيم_تشانيلس_تش_قاموس": "pyvisa_sim.channels.ChDict",
    "بيفيسا_سيم_تشانيلس_تشانيل_بروبيرتي": "pyvisa_sim.channels.ChannelProperty",
    "بيفيسا_سيم_تشانيلس_تشانيل_بروبيرتي_جلب_قيمة": "pyvisa_sim.channels.ChannelProperty.get_value",
    "بيفيسا_سيم_تشانيلس_تشانيل_بروبيرتي_ضبط_قيمة": "pyvisa_sim.channels.ChannelProperty.set_value",
    "بيفيسا_سيم_تشانيلس_تشانيل_بروبيرتي_ينيت_قيمة": "pyvisa_sim.channels.ChannelProperty.init_value",
    "بيفيسا_سيم_تشانيلس_تشانيلس": "pyvisa_sim.channels.Channels",
    "بيفيسا_سيم_تشانيلس_تشانيلس_أضف_بروبيرتي": "pyvisa_sim.channels.Channels.add_property",
    "بيفيسا_سيم_تشانيلس_تشانيلس_أضف_ديالوجوي": "pyvisa_sim.channels.Channels.add_dialogue",
    "بيفيسا_سيم_تشانيلس_تشانيلس_طابق": "pyvisa_sim.channels.Channels.match",
    "بيفيسا_سيم_تيستسويت_تيست_بارسير_تيست_جلب_تريبليت": "pyvisa_sim.testsuite.test_parser.test_get_triplet",
    "بيفيسا_سيم_تيستسويت_تيست_بارسير_تيست_جلب_تريبليت_ريكويريس_كويري_مفتاح": "pyvisa_sim.testsuite.test_parser.test_get_triplet_requires_query_key",
    "بيفيسا_سيم_تيستسويت_تيست_بارسير_تيست_جلب_زوج": "pyvisa_sim.testsuite.test_parser.test_get_pair",
    "بيفيسا_سيم_تيستسويت_تيست_بارسير_تيست_جلب_زوج_ريكويريس_كويري_مفتاح": "pyvisa_sim.testsuite.test_parser.test_get_pair_requires_query_key",
    "بيفيسا_سيم_تيستسويت_تيست_تشانيل_اسيرت_ينسترومينت_ريسبونس": "pyvisa_sim.testsuite.test_channel.assert_instrument_response",
    "بيفيسا_سيم_تيستسويت_تيست_تشانيل_تيست_ينسترومينت_ويث_تشانيل_بريسيليكتيون": "pyvisa_sim.testsuite.test_channel.test_instrument_with_channel_preselection",
    "بيفيسا_سيم_تيستسويت_تيست_تشانيل_تيست_ينسترومينت_ويث_ينلين_سيليكتيون": "pyvisa_sim.testsuite.test_channel.test_instrument_with_inline_selection",
    "بيفيسا_سيم_تيستسويت_تيست_سيريال_تيست_سيريال_اكتب_ويث_تيرميناتيون_آخر_بيت": "pyvisa_sim.testsuite.test_serial.test_serial_write_with_termination_last_bit",
    "بيفيسا_سيم_تيستسويت_تيست_كل_اسيرت_ينسترومينت_ريسبونس": "pyvisa_sim.testsuite.test_all.assert_instrument_response",
    "بيفيسا_سيم_تيستسويت_تيست_كل_تيست_ديفيك_اكتب_تسجيل": "pyvisa_sim.testsuite.test_all.test_device_write_logging",
    "بيفيسا_سيم_تيستسويت_تيست_كل_تيست_قائمة": "pyvisa_sim.testsuite.test_all.test_list",
    "بيفيسا_سيم_تيستسويت_تيست_كل_تيست_مولتيبل_اوتبوتس": "pyvisa_sim.testsuite.test_all.test_multiple_outputs",
    "بيفيسا_سيم_تيستسويت_تيست_كل_تيست_ينسترومينت_عند_ينفاليد_قيم": "pyvisa_sim.testsuite.test_all.test_instrument_on_invalid_values",
    "بيفيسا_سيم_تيستسويت_تيست_كل_تيست_ينسترومينت_فور_خطأ_حالة": "pyvisa_sim.testsuite.test_all.test_instrument_for_error_state",
    "بيفيسا_سيم_تيستسويت_تيست_كل_تيست_ينسترومينتس": "pyvisa_sim.testsuite.test_all.test_instruments",
    "بيفيسا_سيم_تيستسويت_تيست_كل_تيست_ينسترومينتس_عند_ينفاليد_كوماند": "pyvisa_sim.testsuite.test_all.test_instruments_on_invalid_command",
    "بيفيسا_سيم_تيستسويت_تيست_كل_تيست_ينسترومينتس_ويث_تيمياوتس": "pyvisa_sim.testsuite.test_all.test_instruments_with_timeouts",
    "بيفيسا_سيم_تيستسويت_تيست_كومون_تيست_إنشاء_بيتماسك": "pyvisa_sim.testsuite.test_common.test_create_bitmask",
    "بيفيسا_سيم_تيستسويت_تيست_كومون_تيست_تكرار_بايتات": "pyvisa_sim.testsuite.test_common.test_iter_bytes",
    "بيفيسا_سيم_تيستسويت_تيست_كومون_تيست_تكرار_بايتات_ريسيس_عند_باد_بيانات_بيتس": "pyvisa_sim.testsuite.test_common.test_iter_bytes_raises_on_bad_data_bits",
    "بيفيسا_سيم_تيستسويت_تيست_كومون_تيست_تكرار_بايتات_ويث_سيند_نهاية_ريكويريس_بيانات_بيتس": "pyvisa_sim.testsuite.test_common.test_iter_bytes_with_send_end_requires_data_bits",
    "بيفيسا_سيم_ديفيسيس_خطأ_كويوي": "pyvisa_sim.devices.ErrorQueue",
    "بيفيسا_سيم_ديفيسيس_خطأ_كويوي_ألحق": "pyvisa_sim.devices.ErrorQueue.append",
    "بيفيسا_سيم_ديفيسيس_خطأ_كويوي_امسح": "pyvisa_sim.devices.ErrorQueue.clear",
    "بيفيسا_سيم_ديفيسيس_ديفيسيس": "pyvisa_sim.devices.Devices",
    "بيفيسا_سيم_ديفيسيس_ديفيسيس_أضف_ديفيك": "pyvisa_sim.devices.Devices.add_device",
    "بيفيسا_سيم_ديفيسيس_ديفيسيس_قائمة_ريساورسيس": "pyvisa_sim.devices.Devices.list_resources",
    "بيفيسا_سيم_ديفيسيس_ديفيك": "pyvisa_sim.devices.Device",
    "بيفيسا_سيم_ديفيسيس_ديفيك_أضف_تشانيلس": "pyvisa_sim.devices.Device.add_channels",
    "بيفيسا_سيم_ديفيسيس_ديفيك_أضف_خطأ_هاندلير": "pyvisa_sim.devices.Device.add_error_handler",
    "بيفيسا_سيم_ديفيسيس_ديفيك_أضف_يوم": "pyvisa_sim.devices.Device.add_eom",
    "بيفيسا_سيم_ديفيسيس_ديفيك_اقرأ": "pyvisa_sim.devices.Device.read",
    "بيفيسا_سيم_ديفيسيس_ديفيك_اكتب": "pyvisa_sim.devices.Device.write",
    "بيفيسا_سيم_ديفيسيس_ديفيك_خطأ_ريسبونس": "pyvisa_sim.devices.Device.error_response",
    "بيفيسا_سيم_ديفيسيس_ستاتوس_ريجيستير": "pyvisa_sim.devices.StatusRegister",
    "بيفيسا_سيم_ديفيسيس_ستاتوس_ريجيستير_امسح": "pyvisa_sim.devices.StatusRegister.clear",
    "بيفيسا_سيم_ديفيسيس_ستاتوس_ريجيستير_ضبط": "pyvisa_sim.devices.StatusRegister.set",
    "بيفيسا_سيم_ديفيسيس_ستاتوس_ريجيستير_مفاتيح": "pyvisa_sim.devices.StatusRegister.keys",
    "بيفيسا_سيم_سيسيونس_تكبيب_TCPIP_سوكيت_سيسيون": "pyvisa_sim.sessions.tcpip.TCPIPSocketSession",
    "بيفيسا_سيم_سيسيونس_تكبيب_TCPIP_سوكيت_سيسيون_بعد_بارسينج": "pyvisa_sim.sessions.tcpip.TCPIPSocketSession.after_parsing",
    "بيفيسا_سيم_سيسيونس_تكبيب_TCPIP_ينسترومينت_سيسيون": "pyvisa_sim.sessions.tcpip.TCPIPInstrumentSession",
    "بيفيسا_سيم_سيسيونس_تكبيب_TCPIP_ينسترومينت_سيسيون_بعد_بارسينج": "pyvisa_sim.sessions.tcpip.TCPIPInstrumentSession.after_parsing",
    "بيفيسا_سيم_سيسيونس_تكبيب_أساس_TCPIP_سيسيون": "pyvisa_sim.sessions.tcpip.BaseTCPIPSession",
    "بيفيسا_سيم_سيسيونس_جبيب_GPIB_ينسترومينت_سيسيون": "pyvisa_sim.sessions.gpib.GPIBInstrumentSession",
    "بيفيسا_سيم_سيسيونس_جبيب_GPIB_ينسترومينت_سيسيون_بعد_بارسينج": "pyvisa_sim.sessions.gpib.GPIBInstrumentSession.after_parsing",
    "بيفيسا_سيم_سيسيونس_سيريال_سيريال_ينسترومينت_سيسيون": "pyvisa_sim.sessions.serial.SerialInstrumentSession",
    "بيفيسا_سيم_سيسيونس_سيريال_سيريال_ينسترومينت_سيسيون_اكتب": "pyvisa_sim.sessions.serial.SerialInstrumentSession.write",
    "بيفيسا_سيم_سيسيونس_سيريال_سيريال_ينسترومينت_سيسيون_بعد_بارسينج": "pyvisa_sim.sessions.serial.SerialInstrumentSession.after_parsing",
    "بيفيسا_سيم_سيسيونس_سيسيون_سيسيون": "pyvisa_sim.sessions.session.Session",
    "بيفيسا_سيم_سيسيونس_سيسيون_سيسيون_بعد_بارسينج": "pyvisa_sim.sessions.session.Session.after_parsing",
    "بيفيسا_سيم_سيسيونس_سيسيون_سيسيون_جلب_اتريبوت": "pyvisa_sim.sessions.session.Session.get_attribute",
    "بيفيسا_سيم_سيسيونس_سيسيون_سيسيون_جلب_سيسيون_كلاس": "pyvisa_sim.sessions.session.Session.get_session_class",
    "بيفيسا_سيم_سيسيونس_سيسيون_سيسيون_ريجيستير": "pyvisa_sim.sessions.session.Session.register",
    "بيفيسا_سيم_سيسيونس_سيسيون_سيسيون_ضبط_اتريبوت": "pyvisa_sim.sessions.session.Session.set_attribute",
    "بيفيسا_سيم_سيسيونس_سيسيون_ميساج_باسيد_سيسيون": "pyvisa_sim.sessions.session.MessageBasedSession",
    "بيفيسا_سيم_سيسيونس_سيسيون_ميساج_باسيد_سيسيون_اقرأ": "pyvisa_sim.sessions.session.MessageBasedSession.read",
    "بيفيسا_سيم_سيسيونس_سيسيون_ميساج_باسيد_سيسيون_اكتب": "pyvisa_sim.sessions.session.MessageBasedSession.write",
    "بيفيسا_سيم_سيسيونس_وسب_USB_راو_سيسيون": "pyvisa_sim.sessions.usb.USBRawSession",
    "بيفيسا_سيم_سيسيونس_وسب_USB_ينسترومينت_سيسيون": "pyvisa_sim.sessions.usb.USBInstrumentSession",
    "بيفيسا_سيم_سيسيونس_وسب_أساس_USB_سيسيون": "pyvisa_sim.sessions.usb.BaseUSBSession",
    "بيفيسا_سيم_سيسيونس_وسب_أساس_USB_سيسيون_بعد_بارسينج": "pyvisa_sim.sessions.usb.BaseUSBSession.after_parsing",
    "بيفيسا_سيم_كومبونينت_إلى_بايتات": "pyvisa_sim.component.to_bytes",
    "بيفيسا_سيم_كومبونينت_بروبيرتي": "pyvisa_sim.component.Property",
    "بيفيسا_سيم_كومبونينت_بروبيرتي_جلب_قيمة": "pyvisa_sim.component.Property.get_value",
    "بيفيسا_سيم_كومبونينت_بروبيرتي_ضبط_قيمة": "pyvisa_sim.component.Property.set_value",
    "بيفيسا_سيم_كومبونينت_بروبيرتي_فاليدات_قيمة": "pyvisa_sim.component.Property.validate_value",
    "بيفيسا_سيم_كومبونينت_بروبيرتي_ينيت_قيمة": "pyvisa_sim.component.Property.init_value",
    "بيفيسا_سيم_كومبونينت_ريسبونسيس": "pyvisa_sim.component.Responses",
    "بيفيسا_سيم_كومبونينت_سبيكس": "pyvisa_sim.component.Specs",
    "بيفيسا_سيم_كومبونينت_عشوائي_ريسبونس": "pyvisa_sim.component.random_response",
    "بيفيسا_سيم_كومبونينت_كومبونينت": "pyvisa_sim.component.Component",
    "بيفيسا_سيم_كومبونينت_كومبونينت_أضف_بروبيرتي": "pyvisa_sim.component.Component.add_property",
    "بيفيسا_سيم_كومبونينت_كومبونينت_أضف_ديالوجوي": "pyvisa_sim.component.Component.add_dialogue",
    "بيفيسا_سيم_كومبونينت_كومبونينت_طابق": "pyvisa_sim.component.Component.match",
    "بيفيسا_سيم_كومون_تكرار_بايتات": "pyvisa_sim.common.iter_bytes",
    "بيفيسا_سيم_كومون_صحيح_إلى_بيت": "pyvisa_sim.common.int_to_byte",
    "بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري": "pyvisa_sim.highlevel.SimVisaLibrary",
    "بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_أغلق": "pyvisa_sim.highlevel.SimVisaLibrary.close",
    "بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_افتح": "pyvisa_sim.highlevel.SimVisaLibrary.open",
    "بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_افتح_افتراضي_ريساورك_ماناجير": "pyvisa_sim.highlevel.SimVisaLibrary.open_default_resource_manager",
    "بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_اقرأ": "pyvisa_sim.highlevel.SimVisaLibrary.read",
    "بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_اكتب": "pyvisa_sim.highlevel.SimVisaLibrary.write",
    "بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_تجاهل_يفينتس": "pyvisa_sim.highlevel.SimVisaLibrary.discard_events",
    "بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_جلب_اتريبوت": "pyvisa_sim.highlevel.SimVisaLibrary.get_attribute",
    "بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_جلب_ديبوج_معلومات": "pyvisa_sim.highlevel.SimVisaLibrary.get_debug_info",
    "بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_جلب_ليبراري_باثس": "pyvisa_sim.highlevel.SimVisaLibrary.get_library_paths",
    "بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_ديسابل_يفينت": "pyvisa_sim.highlevel.SimVisaLibrary.disable_event",
    "بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_ضبط_اتريبوت": "pyvisa_sim.highlevel.SimVisaLibrary.set_attribute",
    "بيفيسا_سيم_هيغليفيل_سيم_فيسا_ليبراري_قائمة_ريساورسيس": "pyvisa_sim.highlevel.SimVisaLibrary.list_resources",
}

PYVISA_SIM_CONSTS = {
    "بيفيسا_سيم_بارسير_SPEC_فيرسيون": "pyvisa_sim.parser.SPEC_VERSION",
    "بيفيسا_سيم_تشانيلس_TYPE_تشيكينج": "pyvisa_sim.channels.TYPE_CHECKING",
}

IMPORT_MODULES = ['pyvisa_sim', 'pyvisa_sim.channels', 'pyvisa_sim.common', 'pyvisa_sim.component', 'pyvisa_sim.devices', 'pyvisa_sim.highlevel', 'pyvisa_sim.parser', 'pyvisa_sim.sessions.gpib', 'pyvisa_sim.sessions.serial', 'pyvisa_sim.sessions.session', 'pyvisa_sim.sessions.tcpip', 'pyvisa_sim.sessions.usb', 'pyvisa_sim.testsuite.test_all', 'pyvisa_sim.testsuite.test_channel', 'pyvisa_sim.testsuite.test_common', 'pyvisa_sim.testsuite.test_parser', 'pyvisa_sim.testsuite.test_serial']
IMPORT_CHECK = r"(?<![\w.])(?:pyvisa_sim)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYVISA_SIM_HELP = [
    "# pyvisa_sim - مكتبة pyvisa_sim للغة APL",
]

_PYVISA_SIM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyvisa_sim_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYVISA_SIM_CONSTS:
        return PYVISA_SIM_CONSTS[word]
    if word in PYVISA_SIM_FUNCS:
        return PYVISA_SIM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYVISA_SIM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYVISA_SIM_TOKEN.sub(_pyvisa_sim_replace, text)
