# Project File Tree

```text
.
├── .env
├── .gitignore
├── A Web-Based Institutional Workflow Automation Platform.pdf
├── SYNOPSIS REPORT - Copy1.pdf
├── add_last_login_column.py
├── app
│   ├── __init__.py
│   ├── blueprints
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── approvals.py
│   │   ├── auth.py
│   │   ├── dept_head.py
│   │   ├── events.py
│   │   ├── faculty.py
│   │   ├── main.py
│   │   └── user.py
│   ├── config.py
│   ├── error_handlers.py
│   ├── forms
│   │   ├── auth_form.py
│   │   └── event_form.py
│   ├── models
│   │   ├── approval.py
│   │   ├── audit.py
│   │   ├── config.py
│   │   ├── department.py
│   │   ├── event.py
│   │   └── user.py
│   ├── routes
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── auth.py
│   │   ├── event.py
│   │   └── main.py
│   ├── services
│   ├── static
│   │   ├── css
│   │   │   └── style.css
│   │   ├── favicon.ico
│   │   ├── images
│   │   │   ├── favicon.png
│   │   │   ├── logo.png
│   │   │   └── maintenance.png
│   │   ├── js
│   │   │   └── password_strength.js
│   │   └── uploads
│   │       └── profiles
│   │           └── user_6_1773595675.jpg
│   ├── templates
│   │   ├── about.html
│   │   ├── admin
│   │   │   ├── admin_dashboard.html
│   │   │   ├── all_events.html
│   │   │   ├── audit_logs.html
│   │   │   ├── create_user.html
│   │   │   ├── dashboard.html
│   │   │   ├── flagged_accounts.html
│   │   │   ├── manage_users.html
│   │   │   ├── reassign_events.html
│   │   │   ├── system_settings.html
│   │   │   ├── users.html
│   │   │   └── workflow_analytics.html
│   │   ├── auth
│   │   │   ├── login.html
│   │   │   ├── profile_settings.html
│   │   │   └── register.html
│   │   ├── base.html
│   │   ├── dept_head
│   │   │   ├── dashboard.html
│   │   │   ├── dept_approved.html
│   │   │   ├── dept_head_dashboard.html
│   │   │   ├── dept_rejected.html
│   │   │   ├── forward_admin.html
│   │   │   ├── pending_dept.html
│   │   │   └── review.html
│   │   ├── errors
│   │   │   ├── 400.html
│   │   │   ├── 403.html
│   │   │   ├── 404.html
│   │   │   ├── 429.html
│   │   │   ├── 500.html
│   │   │   ├── 503.html
│   │   │   └── csrf_error.html
│   │   ├── event
│   │   │   └── create.html
│   │   ├── events
│   │   │   ├── confirmation.html
│   │   │   ├── create.html
│   │   │   ├── edit.html
│   │   │   └── placeholder.html
│   │   ├── faculty
│   │   │   ├── dashboard.html
│   │   │   ├── faculty_approved.html
│   │   │   ├── faculty_dashboard.html
│   │   │   ├── faculty_rejected.html
│   │   │   ├── forward_to_dept.html
│   │   │   ├── pending_faculty.html
│   │   │   └── review.html
│   │   ├── index.html
│   │   ├── layout.html
│   │   ├── main
│   │   │   ├── about.html
│   │   │   ├── dashboard.html
│   │   │   ├── help_support.html
│   │   │   └── index.html
│   │   ├── shared
│   │   │   ├── event_status_badge.html
│   │   │   ├── pagination.html
│   │   │   ├── review_form.html
│   │   │   └── search_filter.html
│   │   ├── student
│   │   │   ├── create_report.html
│   │   │   ├── my_reports.html
│   │   │   ├── student_dashboard.html
│   │   │   ├── track_status.html
│   │   │   └── track_status_list.html
│   │   └── user
│   └── utils
│       ├── audit_helper.py
│       ├── decorators.py
│       ├── logger.py
│       ├── notification_service.py
│       ├── optimization.py
│       ├── pdf_helper.py
│       ├── search.py
│       ├── security.py
│       └── workflow.py
├── check_db_uri.py
├── config.py
├── error.log
├── fix_roles.py
├── implementation_plan.md
├── migrate_phase6_extras.py
├── phase5_summary.md.resolved
├── phase6_security_checklist.md.resolved
├── quick_server.bat
├── requirements.txt
├── run.py
├── run_server.bat
├── scripts
│   ├── migrate_v7.py
│   └── reset_system.py
├── seed_data.py
├── seed_phase4.py
├── seed_phase5.py
├── setup.sh
└── venv
    ├── Include
    │   └── site
    │       └── python3.12
    │           └── greenlet
    │               └── greenlet.h
    ├── Lib
    │   └── site-packages
    │       ├── 81d243bd2c585b0f4821__mypyc.cp312-win_amd64.pyd
    │       ├── Flask_Limiter-3.5.0.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE.txt
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   ├── WHEEL
    │       │   ├── entry_points.txt
    │       │   └── top_level.txt
    │       ├── Flask_Login-0.6.3.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   ├── WHEEL
    │       │   └── top_level.txt
    │       ├── PIL
    │       │   ├── AvifImagePlugin.py
    │       │   ├── BdfFontFile.py
    │       │   ├── BlpImagePlugin.py
    │       │   ├── BmpImagePlugin.py
    │       │   ├── BufrStubImagePlugin.py
    │       │   ├── ContainerIO.py
    │       │   ├── CurImagePlugin.py
    │       │   ├── DcxImagePlugin.py
    │       │   ├── DdsImagePlugin.py
    │       │   ├── EpsImagePlugin.py
    │       │   ├── ExifTags.py
    │       │   ├── FitsImagePlugin.py
    │       │   ├── FliImagePlugin.py
    │       │   ├── FontFile.py
    │       │   ├── FpxImagePlugin.py
    │       │   ├── FtexImagePlugin.py
    │       │   ├── GbrImagePlugin.py
    │       │   ├── GdImageFile.py
    │       │   ├── GifImagePlugin.py
    │       │   ├── GimpGradientFile.py
    │       │   ├── GimpPaletteFile.py
    │       │   ├── GribStubImagePlugin.py
    │       │   ├── Hdf5StubImagePlugin.py
    │       │   ├── IcnsImagePlugin.py
    │       │   ├── IcoImagePlugin.py
    │       │   ├── ImImagePlugin.py
    │       │   ├── Image.py
    │       │   ├── ImageChops.py
    │       │   ├── ImageCms.py
    │       │   ├── ImageColor.py
    │       │   ├── ImageDraw.py
    │       │   ├── ImageDraw2.py
    │       │   ├── ImageEnhance.py
    │       │   ├── ImageFile.py
    │       │   ├── ImageFilter.py
    │       │   ├── ImageFont.py
    │       │   ├── ImageGrab.py
    │       │   ├── ImageMath.py
    │       │   ├── ImageMode.py
    │       │   ├── ImageMorph.py
    │       │   ├── ImageOps.py
    │       │   ├── ImagePalette.py
    │       │   ├── ImagePath.py
    │       │   ├── ImageQt.py
    │       │   ├── ImageSequence.py
    │       │   ├── ImageShow.py
    │       │   ├── ImageStat.py
    │       │   ├── ImageText.py
    │       │   ├── ImageTk.py
    │       │   ├── ImageTransform.py
    │       │   ├── ImageWin.py
    │       │   ├── ImtImagePlugin.py
    │       │   ├── IptcImagePlugin.py
    │       │   ├── Jpeg2KImagePlugin.py
    │       │   ├── JpegImagePlugin.py
    │       │   ├── JpegPresets.py
    │       │   ├── McIdasImagePlugin.py
    │       │   ├── MicImagePlugin.py
    │       │   ├── MpegImagePlugin.py
    │       │   ├── MpoImagePlugin.py
    │       │   ├── MspImagePlugin.py
    │       │   ├── PSDraw.py
    │       │   ├── PaletteFile.py
    │       │   ├── PalmImagePlugin.py
    │       │   ├── PcdImagePlugin.py
    │       │   ├── PcfFontFile.py
    │       │   ├── PcxImagePlugin.py
    │       │   ├── PdfImagePlugin.py
    │       │   ├── PdfParser.py
    │       │   ├── PixarImagePlugin.py
    │       │   ├── PngImagePlugin.py
    │       │   ├── PpmImagePlugin.py
    │       │   ├── PsdImagePlugin.py
    │       │   ├── QoiImagePlugin.py
    │       │   ├── SgiImagePlugin.py
    │       │   ├── SpiderImagePlugin.py
    │       │   ├── SunImagePlugin.py
    │       │   ├── TarIO.py
    │       │   ├── TgaImagePlugin.py
    │       │   ├── TiffImagePlugin.py
    │       │   ├── TiffTags.py
    │       │   ├── WalImageFile.py
    │       │   ├── WebPImagePlugin.py
    │       │   ├── WmfImagePlugin.py
    │       │   ├── XVThumbImagePlugin.py
    │       │   ├── XbmImagePlugin.py
    │       │   ├── XpmImagePlugin.py
    │       │   ├── __init__.py
    │       │   ├── __main__.py
    │       │   ├── _avif.cp312-win_amd64.pyd
    │       │   ├── _avif.pyi
    │       │   ├── _binary.py
    │       │   ├── _deprecate.py
    │       │   ├── _imaging.cp312-win_amd64.pyd
    │       │   ├── _imaging.pyi
    │       │   ├── _imagingcms.cp312-win_amd64.pyd
    │       │   ├── _imagingcms.pyi
    │       │   ├── _imagingft.cp312-win_amd64.pyd
    │       │   ├── _imagingft.pyi
    │       │   ├── _imagingmath.cp312-win_amd64.pyd
    │       │   ├── _imagingmath.pyi
    │       │   ├── _imagingmorph.cp312-win_amd64.pyd
    │       │   ├── _imagingmorph.pyi
    │       │   ├── _imagingtk.cp312-win_amd64.pyd
    │       │   ├── _imagingtk.pyi
    │       │   ├── _tkinter_finder.py
    │       │   ├── _typing.py
    │       │   ├── _util.py
    │       │   ├── _version.py
    │       │   ├── _webp.cp312-win_amd64.pyd
    │       │   ├── _webp.pyi
    │       │   ├── features.py
    │       │   ├── py.typed
    │       │   └── report.py
    │       ├── SQLAlchemy-2.0.20.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   ├── WHEEL
    │       │   └── top_level.txt
    │       ├── bleach
    │       │   ├── __init__.py
    │       │   ├── _vendor
    │       │   │   ├── README.rst
    │       │   │   ├── __init__.py
    │       │   │   ├── html5lib
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _ihatexml.py
    │       │   │   │   ├── _inputstream.py
    │       │   │   │   ├── _tokenizer.py
    │       │   │   │   ├── _trie
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── _base.py
    │       │   │   │   │   └── py.py
    │       │   │   │   ├── _utils.py
    │       │   │   │   ├── constants.py
    │       │   │   │   ├── filters
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── alphabeticalattributes.py
    │       │   │   │   │   ├── base.py
    │       │   │   │   │   ├── inject_meta_charset.py
    │       │   │   │   │   ├── lint.py
    │       │   │   │   │   ├── optionaltags.py
    │       │   │   │   │   ├── sanitizer.py
    │       │   │   │   │   └── whitespace.py
    │       │   │   │   ├── html5parser.py
    │       │   │   │   ├── serializer.py
    │       │   │   │   ├── treeadapters
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── genshi.py
    │       │   │   │   │   └── sax.py
    │       │   │   │   ├── treebuilders
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── base.py
    │       │   │   │   │   ├── dom.py
    │       │   │   │   │   ├── etree.py
    │       │   │   │   │   └── etree_lxml.py
    │       │   │   │   └── treewalkers
    │       │   │   │       ├── __init__.py
    │       │   │   │       ├── base.py
    │       │   │   │       ├── dom.py
    │       │   │   │       ├── etree.py
    │       │   │   │       ├── etree_lxml.py
    │       │   │   │       └── genshi.py
    │       │   │   ├── html5lib-1.1.dist-info
    │       │   │   │   ├── AUTHORS.rst
    │       │   │   │   ├── INSTALLER
    │       │   │   │   ├── LICENSE
    │       │   │   │   ├── METADATA
    │       │   │   │   ├── RECORD
    │       │   │   │   ├── REQUESTED
    │       │   │   │   ├── WHEEL
    │       │   │   │   └── top_level.txt
    │       │   │   ├── parse.py
    │       │   │   ├── parse.py.SHA256SUM
    │       │   │   ├── vendor.txt
    │       │   │   └── vendor_install.sh
    │       │   ├── callbacks.py
    │       │   ├── css_sanitizer.py
    │       │   ├── html5lib_shim.py
    │       │   ├── linkifier.py
    │       │   ├── parse_shim.py
    │       │   └── sanitizer.py
    │       ├── bleach-6.1.0.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   ├── WHEEL
    │       │   └── top_level.txt
    │       ├── blinker
    │       │   ├── __init__.py
    │       │   ├── _utilities.py
    │       │   ├── base.py
    │       │   └── py.typed
    │       ├── blinker-1.9.0.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE.txt
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   └── WHEEL
    │       ├── charset_normalizer
    │       │   ├── __init__.py
    │       │   ├── __main__.py
    │       │   ├── api.py
    │       │   ├── cd.cp312-win_amd64.pyd
    │       │   ├── cd.py
    │       │   ├── cli
    │       │   │   ├── __init__.py
    │       │   │   └── __main__.py
    │       │   ├── constant.py
    │       │   ├── legacy.py
    │       │   ├── md.cp312-win_amd64.pyd
    │       │   ├── md.py
    │       │   ├── models.py
    │       │   ├── py.typed
    │       │   ├── utils.py
    │       │   └── version.py
    │       ├── charset_normalizer-3.4.6.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   ├── entry_points.txt
    │       │   ├── licenses
    │       │   │   └── LICENSE
    │       │   └── top_level.txt
    │       ├── click
    │       │   ├── __init__.py
    │       │   ├── _compat.py
    │       │   ├── _termui_impl.py
    │       │   ├── _textwrap.py
    │       │   ├── _utils.py
    │       │   ├── _winconsole.py
    │       │   ├── core.py
    │       │   ├── decorators.py
    │       │   ├── exceptions.py
    │       │   ├── formatting.py
    │       │   ├── globals.py
    │       │   ├── parser.py
    │       │   ├── py.typed
    │       │   ├── shell_completion.py
    │       │   ├── termui.py
    │       │   ├── testing.py
    │       │   ├── types.py
    │       │   └── utils.py
    │       ├── click-8.3.1.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   └── licenses
    │       │       └── LICENSE.txt
    │       ├── colorama
    │       │   ├── __init__.py
    │       │   ├── ansi.py
    │       │   ├── ansitowin32.py
    │       │   ├── initialise.py
    │       │   ├── tests
    │       │   │   ├── __init__.py
    │       │   │   ├── ansi_test.py
    │       │   │   ├── ansitowin32_test.py
    │       │   │   ├── initialise_test.py
    │       │   │   ├── isatty_test.py
    │       │   │   ├── utils.py
    │       │   │   └── winterm_test.py
    │       │   ├── win32.py
    │       │   └── winterm.py
    │       ├── colorama-0.4.6.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   └── licenses
    │       │       └── LICENSE.txt
    │       ├── dateutil
    │       │   ├── __init__.py
    │       │   ├── _common.py
    │       │   ├── _version.py
    │       │   ├── easter.py
    │       │   ├── parser
    │       │   │   ├── __init__.py
    │       │   │   ├── _parser.py
    │       │   │   └── isoparser.py
    │       │   ├── relativedelta.py
    │       │   ├── rrule.py
    │       │   ├── tz
    │       │   │   ├── __init__.py
    │       │   │   ├── _common.py
    │       │   │   ├── _factories.py
    │       │   │   ├── tz.py
    │       │   │   └── win.py
    │       │   ├── tzwin.py
    │       │   ├── utils.py
    │       │   └── zoneinfo
    │       │       ├── __init__.py
    │       │       ├── dateutil-zoneinfo.tar.gz
    │       │       └── rebuild.py
    │       ├── deprecated
    │       │   ├── __init__.py
    │       │   ├── classic.py
    │       │   ├── params.py
    │       │   └── sphinx.py
    │       ├── deprecated-1.3.1.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   ├── licenses
    │       │   │   └── LICENSE.rst
    │       │   └── top_level.txt
    │       ├── dns
    │       │   ├── __init__.py
    │       │   ├── _asyncbackend.py
    │       │   ├── _asyncio_backend.py
    │       │   ├── _ddr.py
    │       │   ├── _features.py
    │       │   ├── _immutable_ctx.py
    │       │   ├── _trio_backend.py
    │       │   ├── asyncbackend.py
    │       │   ├── asyncquery.py
    │       │   ├── asyncresolver.py
    │       │   ├── dnssec.py
    │       │   ├── dnssecalgs
    │       │   │   ├── __init__.py
    │       │   │   ├── base.py
    │       │   │   ├── cryptography.py
    │       │   │   ├── dsa.py
    │       │   │   ├── ecdsa.py
    │       │   │   ├── eddsa.py
    │       │   │   └── rsa.py
    │       │   ├── dnssectypes.py
    │       │   ├── e164.py
    │       │   ├── edns.py
    │       │   ├── entropy.py
    │       │   ├── enum.py
    │       │   ├── exception.py
    │       │   ├── flags.py
    │       │   ├── grange.py
    │       │   ├── immutable.py
    │       │   ├── inet.py
    │       │   ├── ipv4.py
    │       │   ├── ipv6.py
    │       │   ├── message.py
    │       │   ├── name.py
    │       │   ├── namedict.py
    │       │   ├── nameserver.py
    │       │   ├── node.py
    │       │   ├── opcode.py
    │       │   ├── py.typed
    │       │   ├── query.py
    │       │   ├── quic
    │       │   │   ├── __init__.py
    │       │   │   ├── _asyncio.py
    │       │   │   ├── _common.py
    │       │   │   ├── _sync.py
    │       │   │   └── _trio.py
    │       │   ├── rcode.py
    │       │   ├── rdata.py
    │       │   ├── rdataclass.py
    │       │   ├── rdataset.py
    │       │   ├── rdatatype.py
    │       │   ├── rdtypes
    │       │   │   ├── ANY
    │       │   │   │   ├── AFSDB.py
    │       │   │   │   ├── AMTRELAY.py
    │       │   │   │   ├── AVC.py
    │       │   │   │   ├── CAA.py
    │       │   │   │   ├── CDNSKEY.py
    │       │   │   │   ├── CDS.py
    │       │   │   │   ├── CERT.py
    │       │   │   │   ├── CNAME.py
    │       │   │   │   ├── CSYNC.py
    │       │   │   │   ├── DLV.py
    │       │   │   │   ├── DNAME.py
    │       │   │   │   ├── DNSKEY.py
    │       │   │   │   ├── DS.py
    │       │   │   │   ├── EUI48.py
    │       │   │   │   ├── EUI64.py
    │       │   │   │   ├── GPOS.py
    │       │   │   │   ├── HINFO.py
    │       │   │   │   ├── HIP.py
    │       │   │   │   ├── ISDN.py
    │       │   │   │   ├── L32.py
    │       │   │   │   ├── L64.py
    │       │   │   │   ├── LOC.py
    │       │   │   │   ├── LP.py
    │       │   │   │   ├── MX.py
    │       │   │   │   ├── NID.py
    │       │   │   │   ├── NINFO.py
    │       │   │   │   ├── NS.py
    │       │   │   │   ├── NSEC.py
    │       │   │   │   ├── NSEC3.py
    │       │   │   │   ├── NSEC3PARAM.py
    │       │   │   │   ├── OPENPGPKEY.py
    │       │   │   │   ├── OPT.py
    │       │   │   │   ├── PTR.py
    │       │   │   │   ├── RP.py
    │       │   │   │   ├── RRSIG.py
    │       │   │   │   ├── RT.py
    │       │   │   │   ├── SMIMEA.py
    │       │   │   │   ├── SOA.py
    │       │   │   │   ├── SPF.py
    │       │   │   │   ├── SSHFP.py
    │       │   │   │   ├── TKEY.py
    │       │   │   │   ├── TLSA.py
    │       │   │   │   ├── TSIG.py
    │       │   │   │   ├── TXT.py
    │       │   │   │   ├── URI.py
    │       │   │   │   ├── X25.py
    │       │   │   │   ├── ZONEMD.py
    │       │   │   │   └── __init__.py
    │       │   │   ├── CH
    │       │   │   │   ├── A.py
    │       │   │   │   └── __init__.py
    │       │   │   ├── IN
    │       │   │   │   ├── A.py
    │       │   │   │   ├── AAAA.py
    │       │   │   │   ├── APL.py
    │       │   │   │   ├── DHCID.py
    │       │   │   │   ├── HTTPS.py
    │       │   │   │   ├── IPSECKEY.py
    │       │   │   │   ├── KX.py
    │       │   │   │   ├── NAPTR.py
    │       │   │   │   ├── NSAP.py
    │       │   │   │   ├── NSAP_PTR.py
    │       │   │   │   ├── PX.py
    │       │   │   │   ├── SRV.py
    │       │   │   │   ├── SVCB.py
    │       │   │   │   ├── WKS.py
    │       │   │   │   └── __init__.py
    │       │   │   ├── __init__.py
    │       │   │   ├── dnskeybase.py
    │       │   │   ├── dsbase.py
    │       │   │   ├── euibase.py
    │       │   │   ├── mxbase.py
    │       │   │   ├── nsbase.py
    │       │   │   ├── svcbbase.py
    │       │   │   ├── tlsabase.py
    │       │   │   ├── txtbase.py
    │       │   │   └── util.py
    │       │   ├── renderer.py
    │       │   ├── resolver.py
    │       │   ├── reversename.py
    │       │   ├── rrset.py
    │       │   ├── serial.py
    │       │   ├── set.py
    │       │   ├── tokenizer.py
    │       │   ├── transaction.py
    │       │   ├── tsig.py
    │       │   ├── tsigkeyring.py
    │       │   ├── ttl.py
    │       │   ├── update.py
    │       │   ├── version.py
    │       │   ├── versioned.py
    │       │   ├── win32util.py
    │       │   ├── wire.py
    │       │   ├── xfr.py
    │       │   ├── zone.py
    │       │   ├── zonefile.py
    │       │   └── zonetypes.py
    │       ├── dnspython-2.6.1.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   ├── WHEEL
    │       │   └── licenses
    │       │       └── LICENSE
    │       ├── dotenv
    │       │   ├── __init__.py
    │       │   ├── __main__.py
    │       │   ├── cli.py
    │       │   ├── ipython.py
    │       │   ├── main.py
    │       │   ├── parser.py
    │       │   ├── py.typed
    │       │   ├── variables.py
    │       │   └── version.py
    │       ├── email_validator
    │       │   ├── __init__.py
    │       │   ├── __main__.py
    │       │   ├── deliverability.py
    │       │   ├── exceptions_types.py
    │       │   ├── py.typed
    │       │   ├── rfc_constants.py
    │       │   ├── syntax.py
    │       │   └── validate_email.py
    │       ├── email_validator-2.0.0.post2.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   ├── WHEEL
    │       │   ├── entry_points.txt
    │       │   └── top_level.txt
    │       ├── et_xmlfile
    │       │   ├── __init__.py
    │       │   ├── incremental_tree.py
    │       │   └── xmlfile.py
    │       ├── et_xmlfile-2.0.0.dist-info
    │       │   ├── AUTHORS.txt
    │       │   ├── INSTALLER
    │       │   ├── LICENCE.python
    │       │   ├── LICENCE.rst
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   └── top_level.txt
    │       ├── flask
    │       │   ├── __init__.py
    │       │   ├── __main__.py
    │       │   ├── app.py
    │       │   ├── blueprints.py
    │       │   ├── cli.py
    │       │   ├── config.py
    │       │   ├── ctx.py
    │       │   ├── debughelpers.py
    │       │   ├── globals.py
    │       │   ├── helpers.py
    │       │   ├── json
    │       │   │   ├── __init__.py
    │       │   │   ├── provider.py
    │       │   │   └── tag.py
    │       │   ├── logging.py
    │       │   ├── py.typed
    │       │   ├── scaffold.py
    │       │   ├── sessions.py
    │       │   ├── signals.py
    │       │   ├── templating.py
    │       │   ├── testing.py
    │       │   ├── typing.py
    │       │   ├── views.py
    │       │   └── wrappers.py
    │       ├── flask-2.3.3.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE.rst
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   ├── WHEEL
    │       │   └── entry_points.txt
    │       ├── flask_limiter
    │       │   ├── __init__.py
    │       │   ├── _compat.py
    │       │   ├── _version.py
    │       │   ├── commands.py
    │       │   ├── constants.py
    │       │   ├── contrib
    │       │   │   ├── __init__.py
    │       │   │   └── util.py
    │       │   ├── errors.py
    │       │   ├── extension.py
    │       │   ├── manager.py
    │       │   ├── py.typed
    │       │   ├── typing.py
    │       │   ├── util.py
    │       │   ├── version.py
    │       │   └── wrappers.py
    │       ├── flask_login
    │       │   ├── __about__.py
    │       │   ├── __init__.py
    │       │   ├── config.py
    │       │   ├── login_manager.py
    │       │   ├── mixins.py
    │       │   ├── signals.py
    │       │   ├── test_client.py
    │       │   └── utils.py
    │       ├── flask_sqlalchemy
    │       │   ├── __init__.py
    │       │   ├── cli.py
    │       │   ├── extension.py
    │       │   ├── model.py
    │       │   ├── pagination.py
    │       │   ├── py.typed
    │       │   ├── query.py
    │       │   ├── record_queries.py
    │       │   ├── session.py
    │       │   ├── table.py
    │       │   └── track_modifications.py
    │       ├── flask_sqlalchemy-3.0.5.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE.rst
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   └── WHEEL
    │       ├── flask_wtf
    │       │   ├── __init__.py
    │       │   ├── _compat.py
    │       │   ├── csrf.py
    │       │   ├── file.py
    │       │   ├── form.py
    │       │   ├── i18n.py
    │       │   └── recaptcha
    │       │       ├── __init__.py
    │       │       ├── fields.py
    │       │       ├── validators.py
    │       │       └── widgets.py
    │       ├── flask_wtf-1.2.1.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   ├── WHEEL
    │       │   └── licenses
    │       │       └── LICENSE.rst
    │       ├── greenlet
    │       │   ├── CObjects.cpp
    │       │   ├── PyGreenlet.cpp
    │       │   ├── PyGreenlet.hpp
    │       │   ├── PyGreenletUnswitchable.cpp
    │       │   ├── PyModule.cpp
    │       │   ├── TBrokenGreenlet.cpp
    │       │   ├── TExceptionState.cpp
    │       │   ├── TGreenlet.cpp
    │       │   ├── TGreenlet.hpp
    │       │   ├── TGreenletGlobals.cpp
    │       │   ├── TMainGreenlet.cpp
    │       │   ├── TPythonState.cpp
    │       │   ├── TStackState.cpp
    │       │   ├── TThreadState.hpp
    │       │   ├── TThreadStateCreator.hpp
    │       │   ├── TThreadStateDestroy.cpp
    │       │   ├── TUserGreenlet.cpp
    │       │   ├── __init__.py
    │       │   ├── _greenlet.cp312-win_amd64.pyd
    │       │   ├── greenlet.cpp
    │       │   ├── greenlet.h
    │       │   ├── greenlet_allocator.hpp
    │       │   ├── greenlet_compiler_compat.hpp
    │       │   ├── greenlet_cpython_compat.hpp
    │       │   ├── greenlet_exceptions.hpp
    │       │   ├── greenlet_internal.hpp
    │       │   ├── greenlet_msvc_compat.hpp
    │       │   ├── greenlet_refs.hpp
    │       │   ├── greenlet_slp_switch.hpp
    │       │   ├── greenlet_thread_support.hpp
    │       │   ├── platform
    │       │   │   ├── __init__.py
    │       │   │   ├── setup_switch_x64_masm.cmd
    │       │   │   ├── switch_aarch64_gcc.h
    │       │   │   ├── switch_alpha_unix.h
    │       │   │   ├── switch_amd64_unix.h
    │       │   │   ├── switch_arm32_gcc.h
    │       │   │   ├── switch_arm32_ios.h
    │       │   │   ├── switch_arm64_masm.asm
    │       │   │   ├── switch_arm64_masm.obj
    │       │   │   ├── switch_arm64_msvc.h
    │       │   │   ├── switch_csky_gcc.h
    │       │   │   ├── switch_loongarch64_linux.h
    │       │   │   ├── switch_m68k_gcc.h
    │       │   │   ├── switch_mips_unix.h
    │       │   │   ├── switch_ppc64_aix.h
    │       │   │   ├── switch_ppc64_linux.h
    │       │   │   ├── switch_ppc_aix.h
    │       │   │   ├── switch_ppc_linux.h
    │       │   │   ├── switch_ppc_macosx.h
    │       │   │   ├── switch_ppc_unix.h
    │       │   │   ├── switch_riscv_unix.h
    │       │   │   ├── switch_s390_unix.h
    │       │   │   ├── switch_sh_gcc.h
    │       │   │   ├── switch_sparc_sun_gcc.h
    │       │   │   ├── switch_x32_unix.h
    │       │   │   ├── switch_x64_masm.asm
    │       │   │   ├── switch_x64_masm.obj
    │       │   │   ├── switch_x64_msvc.h
    │       │   │   ├── switch_x86_msvc.h
    │       │   │   └── switch_x86_unix.h
    │       │   ├── slp_platformselect.h
    │       │   └── tests
    │       │       ├── __init__.py
    │       │       ├── _test_extension.c
    │       │       ├── _test_extension.cp312-win_amd64.pyd
    │       │       ├── _test_extension_cpp.cp312-win_amd64.pyd
    │       │       ├── _test_extension_cpp.cpp
    │       │       ├── fail_clearing_run_switches.py
    │       │       ├── fail_cpp_exception.py
    │       │       ├── fail_initialstub_already_started.py
    │       │       ├── fail_slp_switch.py
    │       │       ├── fail_switch_three_greenlets.py
    │       │       ├── fail_switch_three_greenlets2.py
    │       │       ├── fail_switch_two_greenlets.py
    │       │       ├── leakcheck.py
    │       │       ├── test_contextvars.py
    │       │       ├── test_cpp.py
    │       │       ├── test_extension_interface.py
    │       │       ├── test_gc.py
    │       │       ├── test_generator.py
    │       │       ├── test_generator_nested.py
    │       │       ├── test_greenlet.py
    │       │       ├── test_greenlet_trash.py
    │       │       ├── test_interpreter_shutdown.py
    │       │       ├── test_leaks.py
    │       │       ├── test_stack_saved.py
    │       │       ├── test_throw.py
    │       │       ├── test_tracing.py
    │       │       ├── test_version.py
    │       │       └── test_weakref.py
    │       ├── greenlet-3.3.2.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   ├── licenses
    │       │   │   ├── LICENSE
    │       │   │   └── LICENSE.PSF
    │       │   └── top_level.txt
    │       ├── gunicorn
    │       │   ├── __init__.py
    │       │   ├── __main__.py
    │       │   ├── app
    │       │   │   ├── __init__.py
    │       │   │   ├── base.py
    │       │   │   ├── pasterapp.py
    │       │   │   └── wsgiapp.py
    │       │   ├── arbiter.py
    │       │   ├── config.py
    │       │   ├── debug.py
    │       │   ├── errors.py
    │       │   ├── glogging.py
    │       │   ├── http
    │       │   │   ├── __init__.py
    │       │   │   ├── body.py
    │       │   │   ├── errors.py
    │       │   │   ├── message.py
    │       │   │   ├── parser.py
    │       │   │   ├── unreader.py
    │       │   │   └── wsgi.py
    │       │   ├── instrument
    │       │   │   ├── __init__.py
    │       │   │   └── statsd.py
    │       │   ├── pidfile.py
    │       │   ├── reloader.py
    │       │   ├── sock.py
    │       │   ├── systemd.py
    │       │   ├── util.py
    │       │   └── workers
    │       │       ├── __init__.py
    │       │       ├── base.py
    │       │       ├── base_async.py
    │       │       ├── geventlet.py
    │       │       ├── ggevent.py
    │       │       ├── gthread.py
    │       │       ├── gtornado.py
    │       │       ├── sync.py
    │       │       └── workertmp.py
    │       ├── gunicorn-21.2.0.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   ├── WHEEL
    │       │   ├── entry_points.txt
    │       │   └── top_level.txt
    │       ├── idna
    │       │   ├── __init__.py
    │       │   ├── codec.py
    │       │   ├── compat.py
    │       │   ├── core.py
    │       │   ├── idnadata.py
    │       │   ├── intranges.py
    │       │   ├── package_data.py
    │       │   ├── py.typed
    │       │   └── uts46data.py
    │       ├── idna-3.11.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   └── licenses
    │       │       └── LICENSE.md
    │       ├── itsdangerous
    │       │   ├── __init__.py
    │       │   ├── _json.py
    │       │   ├── encoding.py
    │       │   ├── exc.py
    │       │   ├── py.typed
    │       │   ├── serializer.py
    │       │   ├── signer.py
    │       │   ├── timed.py
    │       │   └── url_safe.py
    │       ├── itsdangerous-2.2.0.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE.txt
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   └── WHEEL
    │       ├── jinja2
    │       │   ├── __init__.py
    │       │   ├── _identifier.py
    │       │   ├── async_utils.py
    │       │   ├── bccache.py
    │       │   ├── compiler.py
    │       │   ├── constants.py
    │       │   ├── debug.py
    │       │   ├── defaults.py
    │       │   ├── environment.py
    │       │   ├── exceptions.py
    │       │   ├── ext.py
    │       │   ├── filters.py
    │       │   ├── idtracking.py
    │       │   ├── lexer.py
    │       │   ├── loaders.py
    │       │   ├── meta.py
    │       │   ├── nativetypes.py
    │       │   ├── nodes.py
    │       │   ├── optimizer.py
    │       │   ├── parser.py
    │       │   ├── py.typed
    │       │   ├── runtime.py
    │       │   ├── sandbox.py
    │       │   ├── tests.py
    │       │   ├── utils.py
    │       │   └── visitor.py
    │       ├── jinja2-3.1.6.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   ├── entry_points.txt
    │       │   └── licenses
    │       │       └── LICENSE.txt
    │       ├── limits
    │       │   ├── __init__.py
    │       │   ├── _storage_scheme.py
    │       │   ├── _version.py
    │       │   ├── _version.pyi
    │       │   ├── aio
    │       │   │   ├── __init__.py
    │       │   │   ├── storage
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── memcached
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── bridge.py
    │       │   │   │   │   ├── emcache.py
    │       │   │   │   │   └── memcachio.py
    │       │   │   │   ├── memory.py
    │       │   │   │   ├── mongodb.py
    │       │   │   │   └── redis
    │       │   │   │       ├── __init__.py
    │       │   │   │       ├── bridge.py
    │       │   │   │       ├── coredis.py
    │       │   │   │       ├── redispy.py
    │       │   │   │       └── valkey.py
    │       │   │   └── strategies.py
    │       │   ├── errors.py
    │       │   ├── limits.py
    │       │   ├── py.typed
    │       │   ├── resources
    │       │   │   └── redis
    │       │   │       └── lua_scripts
    │       │   │           ├── acquire_moving_window.lua
    │       │   │           ├── acquire_sliding_window.lua
    │       │   │           ├── clear_keys.lua
    │       │   │           ├── incr_expire.lua
    │       │   │           ├── moving_window.lua
    │       │   │           └── sliding_window.lua
    │       │   ├── storage
    │       │   │   ├── __init__.py
    │       │   │   ├── base.py
    │       │   │   ├── memcached.py
    │       │   │   ├── memory.py
    │       │   │   ├── mongodb.py
    │       │   │   ├── redis.py
    │       │   │   ├── redis_cluster.py
    │       │   │   └── redis_sentinel.py
    │       │   ├── strategies.py
    │       │   ├── typing.py
    │       │   └── util.py
    │       ├── limits-5.8.0.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   └── licenses
    │       │       └── LICENSE.txt
    │       ├── markdown_it
    │       │   ├── __init__.py
    │       │   ├── _compat.py
    │       │   ├── _punycode.py
    │       │   ├── cli
    │       │   │   ├── __init__.py
    │       │   │   └── parse.py
    │       │   ├── common
    │       │   │   ├── __init__.py
    │       │   │   ├── entities.py
    │       │   │   ├── html_blocks.py
    │       │   │   ├── html_re.py
    │       │   │   ├── normalize_url.py
    │       │   │   └── utils.py
    │       │   ├── helpers
    │       │   │   ├── __init__.py
    │       │   │   ├── parse_link_destination.py
    │       │   │   ├── parse_link_label.py
    │       │   │   └── parse_link_title.py
    │       │   ├── main.py
    │       │   ├── parser_block.py
    │       │   ├── parser_core.py
    │       │   ├── parser_inline.py
    │       │   ├── port.yaml
    │       │   ├── presets
    │       │   │   ├── __init__.py
    │       │   │   ├── commonmark.py
    │       │   │   ├── default.py
    │       │   │   └── zero.py
    │       │   ├── py.typed
    │       │   ├── renderer.py
    │       │   ├── ruler.py
    │       │   ├── rules_block
    │       │   │   ├── __init__.py
    │       │   │   ├── blockquote.py
    │       │   │   ├── code.py
    │       │   │   ├── fence.py
    │       │   │   ├── heading.py
    │       │   │   ├── hr.py
    │       │   │   ├── html_block.py
    │       │   │   ├── lheading.py
    │       │   │   ├── list.py
    │       │   │   ├── paragraph.py
    │       │   │   ├── reference.py
    │       │   │   ├── state_block.py
    │       │   │   └── table.py
    │       │   ├── rules_core
    │       │   │   ├── __init__.py
    │       │   │   ├── block.py
    │       │   │   ├── inline.py
    │       │   │   ├── linkify.py
    │       │   │   ├── normalize.py
    │       │   │   ├── replacements.py
    │       │   │   ├── smartquotes.py
    │       │   │   ├── state_core.py
    │       │   │   └── text_join.py
    │       │   ├── rules_inline
    │       │   │   ├── __init__.py
    │       │   │   ├── autolink.py
    │       │   │   ├── backticks.py
    │       │   │   ├── balance_pairs.py
    │       │   │   ├── emphasis.py
    │       │   │   ├── entity.py
    │       │   │   ├── escape.py
    │       │   │   ├── fragments_join.py
    │       │   │   ├── html_inline.py
    │       │   │   ├── image.py
    │       │   │   ├── link.py
    │       │   │   ├── linkify.py
    │       │   │   ├── newline.py
    │       │   │   ├── state_inline.py
    │       │   │   ├── strikethrough.py
    │       │   │   └── text.py
    │       │   ├── token.py
    │       │   ├── tree.py
    │       │   └── utils.py
    │       ├── markdown_it_py-4.0.0.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   ├── entry_points.txt
    │       │   └── licenses
    │       │       ├── LICENSE
    │       │       └── LICENSE.markdown-it
    │       ├── markupsafe
    │       │   ├── __init__.py
    │       │   ├── _native.py
    │       │   ├── _speedups.c
    │       │   ├── _speedups.cp312-win_amd64.pyd
    │       │   ├── _speedups.pyi
    │       │   └── py.typed
    │       ├── markupsafe-3.0.3.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   ├── licenses
    │       │   │   └── LICENSE.txt
    │       │   └── top_level.txt
    │       ├── mdurl
    │       │   ├── __init__.py
    │       │   ├── _decode.py
    │       │   ├── _encode.py
    │       │   ├── _format.py
    │       │   ├── _parse.py
    │       │   ├── _url.py
    │       │   └── py.typed
    │       ├── mdurl-0.1.2.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   └── WHEEL
    │       ├── numpy
    │       │   ├── __config__.py
    │       │   ├── __config__.pyi
    │       │   ├── __init__.cython-30.pxd
    │       │   ├── __init__.pxd
    │       │   ├── __init__.py
    │       │   ├── __init__.pyi
    │       │   ├── _array_api_info.py
    │       │   ├── _array_api_info.pyi
    │       │   ├── _configtool.py
    │       │   ├── _configtool.pyi
    │       │   ├── _core
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── _add_newdocs.py
    │       │   │   ├── _add_newdocs.pyi
    │       │   │   ├── _add_newdocs_scalars.py
    │       │   │   ├── _add_newdocs_scalars.pyi
    │       │   │   ├── _asarray.py
    │       │   │   ├── _asarray.pyi
    │       │   │   ├── _dtype.py
    │       │   │   ├── _dtype.pyi
    │       │   │   ├── _dtype_ctypes.py
    │       │   │   ├── _dtype_ctypes.pyi
    │       │   │   ├── _exceptions.py
    │       │   │   ├── _exceptions.pyi
    │       │   │   ├── _internal.py
    │       │   │   ├── _internal.pyi
    │       │   │   ├── _methods.py
    │       │   │   ├── _methods.pyi
    │       │   │   ├── _multiarray_tests.cp312-win_amd64.lib
    │       │   │   ├── _multiarray_tests.cp312-win_amd64.pyd
    │       │   │   ├── _multiarray_umath.cp312-win_amd64.lib
    │       │   │   ├── _multiarray_umath.cp312-win_amd64.pyd
    │       │   │   ├── _operand_flag_tests.cp312-win_amd64.lib
    │       │   │   ├── _operand_flag_tests.cp312-win_amd64.pyd
    │       │   │   ├── _rational_tests.cp312-win_amd64.lib
    │       │   │   ├── _rational_tests.cp312-win_amd64.pyd
    │       │   │   ├── _simd.cp312-win_amd64.lib
    │       │   │   ├── _simd.cp312-win_amd64.pyd
    │       │   │   ├── _simd.pyi
    │       │   │   ├── _string_helpers.py
    │       │   │   ├── _string_helpers.pyi
    │       │   │   ├── _struct_ufunc_tests.cp312-win_amd64.lib
    │       │   │   ├── _struct_ufunc_tests.cp312-win_amd64.pyd
    │       │   │   ├── _type_aliases.py
    │       │   │   ├── _type_aliases.pyi
    │       │   │   ├── _ufunc_config.py
    │       │   │   ├── _ufunc_config.pyi
    │       │   │   ├── _umath_tests.cp312-win_amd64.lib
    │       │   │   ├── _umath_tests.cp312-win_amd64.pyd
    │       │   │   ├── _umath_tests.pyi
    │       │   │   ├── arrayprint.py
    │       │   │   ├── arrayprint.pyi
    │       │   │   ├── cversions.py
    │       │   │   ├── defchararray.py
    │       │   │   ├── defchararray.pyi
    │       │   │   ├── einsumfunc.py
    │       │   │   ├── einsumfunc.pyi
    │       │   │   ├── fromnumeric.py
    │       │   │   ├── fromnumeric.pyi
    │       │   │   ├── function_base.py
    │       │   │   ├── function_base.pyi
    │       │   │   ├── getlimits.py
    │       │   │   ├── getlimits.pyi
    │       │   │   ├── include
    │       │   │   │   └── numpy
    │       │   │   │       ├── __multiarray_api.c
    │       │   │   │       ├── __multiarray_api.h
    │       │   │   │       ├── __ufunc_api.c
    │       │   │   │       ├── __ufunc_api.h
    │       │   │   │       ├── _neighborhood_iterator_imp.h
    │       │   │   │       ├── _numpyconfig.h
    │       │   │   │       ├── _public_dtype_api_table.h
    │       │   │   │       ├── arrayobject.h
    │       │   │   │       ├── arrayscalars.h
    │       │   │   │       ├── dtype_api.h
    │       │   │   │       ├── halffloat.h
    │       │   │   │       ├── ndarrayobject.h
    │       │   │   │       ├── ndarraytypes.h
    │       │   │   │       ├── npy_2_compat.h
    │       │   │   │       ├── npy_2_complexcompat.h
    │       │   │   │       ├── npy_3kcompat.h
    │       │   │   │       ├── npy_common.h
    │       │   │   │       ├── npy_cpu.h
    │       │   │   │       ├── npy_endian.h
    │       │   │   │       ├── npy_math.h
    │       │   │   │       ├── npy_no_deprecated_api.h
    │       │   │   │       ├── npy_os.h
    │       │   │   │       ├── numpyconfig.h
    │       │   │   │       ├── random
    │       │   │   │       │   ├── LICENSE.txt
    │       │   │   │       │   ├── bitgen.h
    │       │   │   │       │   ├── distributions.h
    │       │   │   │       │   └── libdivide.h
    │       │   │   │       ├── ufuncobject.h
    │       │   │   │       └── utils.h
    │       │   │   ├── lib
    │       │   │   │   ├── npy-pkg-config
    │       │   │   │   │   ├── mlib.ini
    │       │   │   │   │   └── npymath.ini
    │       │   │   │   ├── npymath.lib
    │       │   │   │   └── pkgconfig
    │       │   │   │       └── numpy.pc
    │       │   │   ├── memmap.py
    │       │   │   ├── memmap.pyi
    │       │   │   ├── multiarray.py
    │       │   │   ├── multiarray.pyi
    │       │   │   ├── numeric.py
    │       │   │   ├── numeric.pyi
    │       │   │   ├── numerictypes.py
    │       │   │   ├── numerictypes.pyi
    │       │   │   ├── overrides.py
    │       │   │   ├── overrides.pyi
    │       │   │   ├── printoptions.py
    │       │   │   ├── printoptions.pyi
    │       │   │   ├── records.py
    │       │   │   ├── records.pyi
    │       │   │   ├── shape_base.py
    │       │   │   ├── shape_base.pyi
    │       │   │   ├── strings.py
    │       │   │   ├── strings.pyi
    │       │   │   ├── tests
    │       │   │   │   ├── _locales.py
    │       │   │   │   ├── _natype.py
    │       │   │   │   ├── data
    │       │   │   │   │   ├── astype_copy.pkl
    │       │   │   │   │   ├── generate_umath_validation_data.cpp
    │       │   │   │   │   ├── recarray_from_file.fits
    │       │   │   │   │   ├── umath-validation-set-README.txt
    │       │   │   │   │   ├── umath-validation-set-arccos.csv
    │       │   │   │   │   ├── umath-validation-set-arccosh.csv
    │       │   │   │   │   ├── umath-validation-set-arcsin.csv
    │       │   │   │   │   ├── umath-validation-set-arcsinh.csv
    │       │   │   │   │   ├── umath-validation-set-arctan.csv
    │       │   │   │   │   ├── umath-validation-set-arctanh.csv
    │       │   │   │   │   ├── umath-validation-set-cbrt.csv
    │       │   │   │   │   ├── umath-validation-set-cos.csv
    │       │   │   │   │   ├── umath-validation-set-cosh.csv
    │       │   │   │   │   ├── umath-validation-set-exp.csv
    │       │   │   │   │   ├── umath-validation-set-exp2.csv
    │       │   │   │   │   ├── umath-validation-set-expm1.csv
    │       │   │   │   │   ├── umath-validation-set-log.csv
    │       │   │   │   │   ├── umath-validation-set-log10.csv
    │       │   │   │   │   ├── umath-validation-set-log1p.csv
    │       │   │   │   │   ├── umath-validation-set-log2.csv
    │       │   │   │   │   ├── umath-validation-set-sin.csv
    │       │   │   │   │   ├── umath-validation-set-sinh.csv
    │       │   │   │   │   ├── umath-validation-set-tan.csv
    │       │   │   │   │   └── umath-validation-set-tanh.csv
    │       │   │   │   ├── examples
    │       │   │   │   │   ├── cython
    │       │   │   │   │   │   ├── checks.pyx
    │       │   │   │   │   │   ├── meson.build
    │       │   │   │   │   │   └── setup.py
    │       │   │   │   │   └── limited_api
    │       │   │   │   │       ├── limited_api1.c
    │       │   │   │   │       ├── limited_api2.pyx
    │       │   │   │   │       ├── limited_api_latest.c
    │       │   │   │   │       ├── meson.build
    │       │   │   │   │       └── setup.py
    │       │   │   │   ├── test__exceptions.py
    │       │   │   │   ├── test_abc.py
    │       │   │   │   ├── test_api.py
    │       │   │   │   ├── test_argparse.py
    │       │   │   │   ├── test_array_api_info.py
    │       │   │   │   ├── test_array_coercion.py
    │       │   │   │   ├── test_array_interface.py
    │       │   │   │   ├── test_arraymethod.py
    │       │   │   │   ├── test_arrayobject.py
    │       │   │   │   ├── test_arrayprint.py
    │       │   │   │   ├── test_casting_floatingpoint_errors.py
    │       │   │   │   ├── test_casting_unittests.py
    │       │   │   │   ├── test_conversion_utils.py
    │       │   │   │   ├── test_cpu_dispatcher.py
    │       │   │   │   ├── test_cpu_features.py
    │       │   │   │   ├── test_custom_dtypes.py
    │       │   │   │   ├── test_cython.py
    │       │   │   │   ├── test_datetime.py
    │       │   │   │   ├── test_defchararray.py
    │       │   │   │   ├── test_deprecations.py
    │       │   │   │   ├── test_dlpack.py
    │       │   │   │   ├── test_dtype.py
    │       │   │   │   ├── test_einsum.py
    │       │   │   │   ├── test_errstate.py
    │       │   │   │   ├── test_extint128.py
    │       │   │   │   ├── test_finfo.py
    │       │   │   │   ├── test_function_base.py
    │       │   │   │   ├── test_getlimits.py
    │       │   │   │   ├── test_half.py
    │       │   │   │   ├── test_hashtable.py
    │       │   │   │   ├── test_indexerrors.py
    │       │   │   │   ├── test_indexing.py
    │       │   │   │   ├── test_item_selection.py
    │       │   │   │   ├── test_limited_api.py
    │       │   │   │   ├── test_longdouble.py
    │       │   │   │   ├── test_mem_overlap.py
    │       │   │   │   ├── test_mem_policy.py
    │       │   │   │   ├── test_memmap.py
    │       │   │   │   ├── test_multiarray.py
    │       │   │   │   ├── test_multiprocessing.py
    │       │   │   │   ├── test_multithreading.py
    │       │   │   │   ├── test_nditer.py
    │       │   │   │   ├── test_nep50_promotions.py
    │       │   │   │   ├── test_numeric.py
    │       │   │   │   ├── test_numerictypes.py
    │       │   │   │   ├── test_overrides.py
    │       │   │   │   ├── test_print.py
    │       │   │   │   ├── test_protocols.py
    │       │   │   │   ├── test_records.py
    │       │   │   │   ├── test_regression.py
    │       │   │   │   ├── test_scalar_ctors.py
    │       │   │   │   ├── test_scalar_methods.py
    │       │   │   │   ├── test_scalarbuffer.py
    │       │   │   │   ├── test_scalarinherit.py
    │       │   │   │   ├── test_scalarmath.py
    │       │   │   │   ├── test_scalarprint.py
    │       │   │   │   ├── test_shape_base.py
    │       │   │   │   ├── test_simd.py
    │       │   │   │   ├── test_simd_module.py
    │       │   │   │   ├── test_stringdtype.py
    │       │   │   │   ├── test_strings.py
    │       │   │   │   ├── test_ufunc.py
    │       │   │   │   ├── test_umath.py
    │       │   │   │   ├── test_umath_accuracy.py
    │       │   │   │   ├── test_umath_complex.py
    │       │   │   │   └── test_unicode.py
    │       │   │   ├── umath.py
    │       │   │   └── umath.pyi
    │       │   ├── _distributor_init.py
    │       │   ├── _distributor_init.pyi
    │       │   ├── _expired_attrs_2_0.py
    │       │   ├── _expired_attrs_2_0.pyi
    │       │   ├── _globals.py
    │       │   ├── _globals.pyi
    │       │   ├── _pyinstaller
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── hook-numpy.py
    │       │   │   ├── hook-numpy.pyi
    │       │   │   └── tests
    │       │   │       ├── __init__.py
    │       │   │       ├── pyinstaller-smoke.py
    │       │   │       └── test_pyinstaller.py
    │       │   ├── _pytesttester.py
    │       │   ├── _pytesttester.pyi
    │       │   ├── _typing
    │       │   │   ├── __init__.py
    │       │   │   ├── _add_docstring.py
    │       │   │   ├── _array_like.py
    │       │   │   ├── _char_codes.py
    │       │   │   ├── _dtype_like.py
    │       │   │   ├── _extended_precision.py
    │       │   │   ├── _nbit.py
    │       │   │   ├── _nbit_base.py
    │       │   │   ├── _nbit_base.pyi
    │       │   │   ├── _nested_sequence.py
    │       │   │   ├── _scalars.py
    │       │   │   ├── _shape.py
    │       │   │   ├── _ufunc.py
    │       │   │   └── _ufunc.pyi
    │       │   ├── _utils
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── _convertions.py
    │       │   │   ├── _convertions.pyi
    │       │   │   ├── _inspect.py
    │       │   │   ├── _inspect.pyi
    │       │   │   ├── _pep440.py
    │       │   │   └── _pep440.pyi
    │       │   ├── char
    │       │   │   ├── __init__.py
    │       │   │   └── __init__.pyi
    │       │   ├── conftest.py
    │       │   ├── core
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── _dtype.py
    │       │   │   ├── _dtype.pyi
    │       │   │   ├── _dtype_ctypes.py
    │       │   │   ├── _dtype_ctypes.pyi
    │       │   │   ├── _internal.py
    │       │   │   ├── _multiarray_umath.py
    │       │   │   ├── _utils.py
    │       │   │   ├── arrayprint.py
    │       │   │   ├── defchararray.py
    │       │   │   ├── einsumfunc.py
    │       │   │   ├── fromnumeric.py
    │       │   │   ├── function_base.py
    │       │   │   ├── getlimits.py
    │       │   │   ├── multiarray.py
    │       │   │   ├── numeric.py
    │       │   │   ├── numerictypes.py
    │       │   │   ├── overrides.py
    │       │   │   ├── overrides.pyi
    │       │   │   ├── records.py
    │       │   │   ├── shape_base.py
    │       │   │   └── umath.py
    │       │   ├── ctypeslib
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── _ctypeslib.py
    │       │   │   └── _ctypeslib.pyi
    │       │   ├── doc
    │       │   │   └── ufuncs.py
    │       │   ├── dtypes.py
    │       │   ├── dtypes.pyi
    │       │   ├── exceptions.py
    │       │   ├── exceptions.pyi
    │       │   ├── f2py
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── __main__.py
    │       │   │   ├── __version__.py
    │       │   │   ├── __version__.pyi
    │       │   │   ├── _backends
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── __init__.pyi
    │       │   │   │   ├── _backend.py
    │       │   │   │   ├── _backend.pyi
    │       │   │   │   ├── _distutils.py
    │       │   │   │   ├── _distutils.pyi
    │       │   │   │   ├── _meson.py
    │       │   │   │   ├── _meson.pyi
    │       │   │   │   └── meson.build.template
    │       │   │   ├── _isocbind.py
    │       │   │   ├── _isocbind.pyi
    │       │   │   ├── _src_pyf.py
    │       │   │   ├── _src_pyf.pyi
    │       │   │   ├── auxfuncs.py
    │       │   │   ├── auxfuncs.pyi
    │       │   │   ├── capi_maps.py
    │       │   │   ├── capi_maps.pyi
    │       │   │   ├── cb_rules.py
    │       │   │   ├── cb_rules.pyi
    │       │   │   ├── cfuncs.py
    │       │   │   ├── cfuncs.pyi
    │       │   │   ├── common_rules.py
    │       │   │   ├── common_rules.pyi
    │       │   │   ├── crackfortran.py
    │       │   │   ├── crackfortran.pyi
    │       │   │   ├── diagnose.py
    │       │   │   ├── diagnose.pyi
    │       │   │   ├── f2py2e.py
    │       │   │   ├── f2py2e.pyi
    │       │   │   ├── f90mod_rules.py
    │       │   │   ├── f90mod_rules.pyi
    │       │   │   ├── func2subr.py
    │       │   │   ├── func2subr.pyi
    │       │   │   ├── rules.py
    │       │   │   ├── rules.pyi
    │       │   │   ├── setup.cfg
    │       │   │   ├── src
    │       │   │   │   ├── fortranobject.c
    │       │   │   │   └── fortranobject.h
    │       │   │   ├── symbolic.py
    │       │   │   ├── symbolic.pyi
    │       │   │   ├── tests
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── src
    │       │   │   │   │   ├── abstract_interface
    │       │   │   │   │   │   ├── foo.f90
    │       │   │   │   │   │   └── gh18403_mod.f90
    │       │   │   │   │   ├── array_from_pyobj
    │       │   │   │   │   │   └── wrapmodule.c
    │       │   │   │   │   ├── assumed_shape
    │       │   │   │   │   │   ├── .f2py_f2cmap
    │       │   │   │   │   │   ├── foo_free.f90
    │       │   │   │   │   │   ├── foo_mod.f90
    │       │   │   │   │   │   ├── foo_use.f90
    │       │   │   │   │   │   └── precision.f90
    │       │   │   │   │   ├── block_docstring
    │       │   │   │   │   │   └── foo.f
    │       │   │   │   │   ├── callback
    │       │   │   │   │   │   ├── foo.f
    │       │   │   │   │   │   ├── gh17797.f90
    │       │   │   │   │   │   ├── gh18335.f90
    │       │   │   │   │   │   ├── gh25211.f
    │       │   │   │   │   │   ├── gh25211.pyf
    │       │   │   │   │   │   └── gh26681.f90
    │       │   │   │   │   ├── cli
    │       │   │   │   │   │   ├── gh_22819.pyf
    │       │   │   │   │   │   ├── hi77.f
    │       │   │   │   │   │   └── hiworld.f90
    │       │   │   │   │   ├── common
    │       │   │   │   │   │   ├── block.f
    │       │   │   │   │   │   └── gh19161.f90
    │       │   │   │   │   ├── crackfortran
    │       │   │   │   │   │   ├── accesstype.f90
    │       │   │   │   │   │   ├── common_with_division.f
    │       │   │   │   │   │   ├── data_common.f
    │       │   │   │   │   │   ├── data_multiplier.f
    │       │   │   │   │   │   ├── data_stmts.f90
    │       │   │   │   │   │   ├── data_with_comments.f
    │       │   │   │   │   │   ├── foo_deps.f90
    │       │   │   │   │   │   ├── gh15035.f
    │       │   │   │   │   │   ├── gh17859.f
    │       │   │   │   │   │   ├── gh22648.pyf
    │       │   │   │   │   │   ├── gh23533.f
    │       │   │   │   │   │   ├── gh23598.f90
    │       │   │   │   │   │   ├── gh23598Warn.f90
    │       │   │   │   │   │   ├── gh23879.f90
    │       │   │   │   │   │   ├── gh27697.f90
    │       │   │   │   │   │   ├── gh2848.f90
    │       │   │   │   │   │   ├── operators.f90
    │       │   │   │   │   │   ├── privatemod.f90
    │       │   │   │   │   │   ├── publicmod.f90
    │       │   │   │   │   │   ├── pubprivmod.f90
    │       │   │   │   │   │   └── unicode_comment.f90
    │       │   │   │   │   ├── f2cmap
    │       │   │   │   │   │   ├── .f2py_f2cmap
    │       │   │   │   │   │   └── isoFortranEnvMap.f90
    │       │   │   │   │   ├── isocintrin
    │       │   │   │   │   │   └── isoCtests.f90
    │       │   │   │   │   ├── kind
    │       │   │   │   │   │   └── foo.f90
    │       │   │   │   │   ├── mixed
    │       │   │   │   │   │   ├── foo.f
    │       │   │   │   │   │   ├── foo_fixed.f90
    │       │   │   │   │   │   └── foo_free.f90
    │       │   │   │   │   ├── modules
    │       │   │   │   │   │   ├── gh25337
    │       │   │   │   │   │   │   ├── data.f90
    │       │   │   │   │   │   │   └── use_data.f90
    │       │   │   │   │   │   ├── gh26920
    │       │   │   │   │   │   │   ├── two_mods_with_no_public_entities.f90
    │       │   │   │   │   │   │   └── two_mods_with_one_public_routine.f90
    │       │   │   │   │   │   ├── module_data_docstring.f90
    │       │   │   │   │   │   └── use_modules.f90
    │       │   │   │   │   ├── negative_bounds
    │       │   │   │   │   │   └── issue_20853.f90
    │       │   │   │   │   ├── parameter
    │       │   │   │   │   │   ├── constant_array.f90
    │       │   │   │   │   │   ├── constant_both.f90
    │       │   │   │   │   │   ├── constant_compound.f90
    │       │   │   │   │   │   ├── constant_integer.f90
    │       │   │   │   │   │   ├── constant_non_compound.f90
    │       │   │   │   │   │   └── constant_real.f90
    │       │   │   │   │   ├── quoted_character
    │       │   │   │   │   │   └── foo.f
    │       │   │   │   │   ├── regression
    │       │   │   │   │   │   ├── AB.inc
    │       │   │   │   │   │   ├── assignOnlyModule.f90
    │       │   │   │   │   │   ├── datonly.f90
    │       │   │   │   │   │   ├── f77comments.f
    │       │   │   │   │   │   ├── f77fixedform.f95
    │       │   │   │   │   │   ├── f90continuation.f90
    │       │   │   │   │   │   ├── incfile.f90
    │       │   │   │   │   │   ├── inout.f90
    │       │   │   │   │   │   ├── lower_f2py_fortran.f90
    │       │   │   │   │   │   └── mod_derived_types.f90
    │       │   │   │   │   ├── return_character
    │       │   │   │   │   │   ├── foo77.f
    │       │   │   │   │   │   └── foo90.f90
    │       │   │   │   │   ├── return_complex
    │       │   │   │   │   │   ├── foo77.f
    │       │   │   │   │   │   └── foo90.f90
    │       │   │   │   │   ├── return_integer
    │       │   │   │   │   │   ├── foo77.f
    │       │   │   │   │   │   └── foo90.f90
    │       │   │   │   │   ├── return_logical
    │       │   │   │   │   │   ├── foo77.f
    │       │   │   │   │   │   └── foo90.f90
    │       │   │   │   │   ├── return_real
    │       │   │   │   │   │   ├── foo77.f
    │       │   │   │   │   │   └── foo90.f90
    │       │   │   │   │   ├── routines
    │       │   │   │   │   │   ├── funcfortranname.f
    │       │   │   │   │   │   ├── funcfortranname.pyf
    │       │   │   │   │   │   ├── subrout.f
    │       │   │   │   │   │   └── subrout.pyf
    │       │   │   │   │   ├── size
    │       │   │   │   │   │   └── foo.f90
    │       │   │   │   │   ├── string
    │       │   │   │   │   │   ├── char.f90
    │       │   │   │   │   │   ├── fixed_string.f90
    │       │   │   │   │   │   ├── gh24008.f
    │       │   │   │   │   │   ├── gh24662.f90
    │       │   │   │   │   │   ├── gh25286.f90
    │       │   │   │   │   │   ├── gh25286.pyf
    │       │   │   │   │   │   ├── gh25286_bc.pyf
    │       │   │   │   │   │   ├── scalar_string.f90
    │       │   │   │   │   │   └── string.f
    │       │   │   │   │   └── value_attrspec
    │       │   │   │   │       └── gh21665.f90
    │       │   │   │   ├── test_abstract_interface.py
    │       │   │   │   ├── test_array_from_pyobj.py
    │       │   │   │   ├── test_assumed_shape.py
    │       │   │   │   ├── test_block_docstring.py
    │       │   │   │   ├── test_callback.py
    │       │   │   │   ├── test_character.py
    │       │   │   │   ├── test_common.py
    │       │   │   │   ├── test_crackfortran.py
    │       │   │   │   ├── test_data.py
    │       │   │   │   ├── test_docs.py
    │       │   │   │   ├── test_f2cmap.py
    │       │   │   │   ├── test_f2py2e.py
    │       │   │   │   ├── test_isoc.py
    │       │   │   │   ├── test_kind.py
    │       │   │   │   ├── test_mixed.py
    │       │   │   │   ├── test_modules.py
    │       │   │   │   ├── test_parameter.py
    │       │   │   │   ├── test_pyf_src.py
    │       │   │   │   ├── test_quoted_character.py
    │       │   │   │   ├── test_regression.py
    │       │   │   │   ├── test_return_character.py
    │       │   │   │   ├── test_return_complex.py
    │       │   │   │   ├── test_return_integer.py
    │       │   │   │   ├── test_return_logical.py
    │       │   │   │   ├── test_return_real.py
    │       │   │   │   ├── test_routines.py
    │       │   │   │   ├── test_semicolon_split.py
    │       │   │   │   ├── test_size.py
    │       │   │   │   ├── test_string.py
    │       │   │   │   ├── test_symbolic.py
    │       │   │   │   ├── test_value_attrspec.py
    │       │   │   │   └── util.py
    │       │   │   ├── use_rules.py
    │       │   │   └── use_rules.pyi
    │       │   ├── fft
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── _helper.py
    │       │   │   ├── _helper.pyi
    │       │   │   ├── _pocketfft.py
    │       │   │   ├── _pocketfft.pyi
    │       │   │   ├── _pocketfft_umath.cp312-win_amd64.lib
    │       │   │   ├── _pocketfft_umath.cp312-win_amd64.pyd
    │       │   │   └── tests
    │       │   │       ├── __init__.py
    │       │   │       ├── test_helper.py
    │       │   │       └── test_pocketfft.py
    │       │   ├── lib
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── _array_utils_impl.py
    │       │   │   ├── _array_utils_impl.pyi
    │       │   │   ├── _arraypad_impl.py
    │       │   │   ├── _arraypad_impl.pyi
    │       │   │   ├── _arraysetops_impl.py
    │       │   │   ├── _arraysetops_impl.pyi
    │       │   │   ├── _arrayterator_impl.py
    │       │   │   ├── _arrayterator_impl.pyi
    │       │   │   ├── _datasource.py
    │       │   │   ├── _datasource.pyi
    │       │   │   ├── _format_impl.py
    │       │   │   ├── _format_impl.pyi
    │       │   │   ├── _function_base_impl.py
    │       │   │   ├── _function_base_impl.pyi
    │       │   │   ├── _histograms_impl.py
    │       │   │   ├── _histograms_impl.pyi
    │       │   │   ├── _index_tricks_impl.py
    │       │   │   ├── _index_tricks_impl.pyi
    │       │   │   ├── _iotools.py
    │       │   │   ├── _iotools.pyi
    │       │   │   ├── _nanfunctions_impl.py
    │       │   │   ├── _nanfunctions_impl.pyi
    │       │   │   ├── _npyio_impl.py
    │       │   │   ├── _npyio_impl.pyi
    │       │   │   ├── _polynomial_impl.py
    │       │   │   ├── _polynomial_impl.pyi
    │       │   │   ├── _scimath_impl.py
    │       │   │   ├── _scimath_impl.pyi
    │       │   │   ├── _shape_base_impl.py
    │       │   │   ├── _shape_base_impl.pyi
    │       │   │   ├── _stride_tricks_impl.py
    │       │   │   ├── _stride_tricks_impl.pyi
    │       │   │   ├── _twodim_base_impl.py
    │       │   │   ├── _twodim_base_impl.pyi
    │       │   │   ├── _type_check_impl.py
    │       │   │   ├── _type_check_impl.pyi
    │       │   │   ├── _ufunclike_impl.py
    │       │   │   ├── _ufunclike_impl.pyi
    │       │   │   ├── _user_array_impl.py
    │       │   │   ├── _user_array_impl.pyi
    │       │   │   ├── _utils_impl.py
    │       │   │   ├── _utils_impl.pyi
    │       │   │   ├── _version.py
    │       │   │   ├── _version.pyi
    │       │   │   ├── array_utils.py
    │       │   │   ├── array_utils.pyi
    │       │   │   ├── format.py
    │       │   │   ├── format.pyi
    │       │   │   ├── introspect.py
    │       │   │   ├── introspect.pyi
    │       │   │   ├── mixins.py
    │       │   │   ├── mixins.pyi
    │       │   │   ├── npyio.py
    │       │   │   ├── npyio.pyi
    │       │   │   ├── recfunctions.py
    │       │   │   ├── recfunctions.pyi
    │       │   │   ├── scimath.py
    │       │   │   ├── scimath.pyi
    │       │   │   ├── stride_tricks.py
    │       │   │   ├── stride_tricks.pyi
    │       │   │   ├── tests
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── data
    │       │   │   │   │   ├── py2-np0-objarr.npy
    │       │   │   │   │   ├── py2-objarr.npy
    │       │   │   │   │   ├── py2-objarr.npz
    │       │   │   │   │   ├── py3-objarr.npy
    │       │   │   │   │   ├── py3-objarr.npz
    │       │   │   │   │   ├── python3.npy
    │       │   │   │   │   └── win64python2.npy
    │       │   │   │   ├── test__datasource.py
    │       │   │   │   ├── test__iotools.py
    │       │   │   │   ├── test__version.py
    │       │   │   │   ├── test_array_utils.py
    │       │   │   │   ├── test_arraypad.py
    │       │   │   │   ├── test_arraysetops.py
    │       │   │   │   ├── test_arrayterator.py
    │       │   │   │   ├── test_format.py
    │       │   │   │   ├── test_function_base.py
    │       │   │   │   ├── test_histograms.py
    │       │   │   │   ├── test_index_tricks.py
    │       │   │   │   ├── test_io.py
    │       │   │   │   ├── test_loadtxt.py
    │       │   │   │   ├── test_mixins.py
    │       │   │   │   ├── test_nanfunctions.py
    │       │   │   │   ├── test_packbits.py
    │       │   │   │   ├── test_polynomial.py
    │       │   │   │   ├── test_recfunctions.py
    │       │   │   │   ├── test_regression.py
    │       │   │   │   ├── test_shape_base.py
    │       │   │   │   ├── test_stride_tricks.py
    │       │   │   │   ├── test_twodim_base.py
    │       │   │   │   ├── test_type_check.py
    │       │   │   │   ├── test_ufunclike.py
    │       │   │   │   └── test_utils.py
    │       │   │   ├── user_array.py
    │       │   │   └── user_array.pyi
    │       │   ├── linalg
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── _linalg.py
    │       │   │   ├── _linalg.pyi
    │       │   │   ├── _umath_linalg.cp312-win_amd64.lib
    │       │   │   ├── _umath_linalg.cp312-win_amd64.pyd
    │       │   │   ├── _umath_linalg.pyi
    │       │   │   ├── lapack_lite.cp312-win_amd64.lib
    │       │   │   ├── lapack_lite.cp312-win_amd64.pyd
    │       │   │   ├── lapack_lite.pyi
    │       │   │   └── tests
    │       │   │       ├── __init__.py
    │       │   │       ├── test_deprecations.py
    │       │   │       ├── test_linalg.py
    │       │   │       └── test_regression.py
    │       │   ├── ma
    │       │   │   ├── API_CHANGES.txt
    │       │   │   ├── LICENSE
    │       │   │   ├── README.rst
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── core.py
    │       │   │   ├── core.pyi
    │       │   │   ├── extras.py
    │       │   │   ├── extras.pyi
    │       │   │   ├── mrecords.py
    │       │   │   ├── mrecords.pyi
    │       │   │   ├── tests
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── test_arrayobject.py
    │       │   │   │   ├── test_core.py
    │       │   │   │   ├── test_deprecations.py
    │       │   │   │   ├── test_extras.py
    │       │   │   │   ├── test_mrecords.py
    │       │   │   │   ├── test_old_ma.py
    │       │   │   │   ├── test_regression.py
    │       │   │   │   └── test_subclassing.py
    │       │   │   ├── testutils.py
    │       │   │   └── testutils.pyi
    │       │   ├── matlib.py
    │       │   ├── matlib.pyi
    │       │   ├── matrixlib
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── defmatrix.py
    │       │   │   ├── defmatrix.pyi
    │       │   │   └── tests
    │       │   │       ├── __init__.py
    │       │   │       ├── test_defmatrix.py
    │       │   │       ├── test_interaction.py
    │       │   │       ├── test_masked_matrix.py
    │       │   │       ├── test_matrix_linalg.py
    │       │   │       ├── test_multiarray.py
    │       │   │       ├── test_numeric.py
    │       │   │       └── test_regression.py
    │       │   ├── polynomial
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── _polybase.py
    │       │   │   ├── _polybase.pyi
    │       │   │   ├── _polytypes.pyi
    │       │   │   ├── chebyshev.py
    │       │   │   ├── chebyshev.pyi
    │       │   │   ├── hermite.py
    │       │   │   ├── hermite.pyi
    │       │   │   ├── hermite_e.py
    │       │   │   ├── hermite_e.pyi
    │       │   │   ├── laguerre.py
    │       │   │   ├── laguerre.pyi
    │       │   │   ├── legendre.py
    │       │   │   ├── legendre.pyi
    │       │   │   ├── polynomial.py
    │       │   │   ├── polynomial.pyi
    │       │   │   ├── polyutils.py
    │       │   │   ├── polyutils.pyi
    │       │   │   └── tests
    │       │   │       ├── __init__.py
    │       │   │       ├── test_chebyshev.py
    │       │   │       ├── test_classes.py
    │       │   │       ├── test_hermite.py
    │       │   │       ├── test_hermite_e.py
    │       │   │       ├── test_laguerre.py
    │       │   │       ├── test_legendre.py
    │       │   │       ├── test_polynomial.py
    │       │   │       ├── test_polyutils.py
    │       │   │       ├── test_printing.py
    │       │   │       └── test_symbol.py
    │       │   ├── py.typed
    │       │   ├── random
    │       │   │   ├── LICENSE.md
    │       │   │   ├── __init__.pxd
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── _bounded_integers.cp312-win_amd64.lib
    │       │   │   ├── _bounded_integers.cp312-win_amd64.pyd
    │       │   │   ├── _bounded_integers.pxd
    │       │   │   ├── _bounded_integers.pyi
    │       │   │   ├── _common.cp312-win_amd64.lib
    │       │   │   ├── _common.cp312-win_amd64.pyd
    │       │   │   ├── _common.pxd
    │       │   │   ├── _common.pyi
    │       │   │   ├── _examples
    │       │   │   │   ├── cffi
    │       │   │   │   │   ├── extending.py
    │       │   │   │   │   └── parse.py
    │       │   │   │   ├── cython
    │       │   │   │   │   ├── extending.pyx
    │       │   │   │   │   ├── extending_distributions.pyx
    │       │   │   │   │   └── meson.build
    │       │   │   │   └── numba
    │       │   │   │       ├── extending.py
    │       │   │   │       └── extending_distributions.py
    │       │   │   ├── _generator.cp312-win_amd64.lib
    │       │   │   ├── _generator.cp312-win_amd64.pyd
    │       │   │   ├── _generator.pyi
    │       │   │   ├── _mt19937.cp312-win_amd64.lib
    │       │   │   ├── _mt19937.cp312-win_amd64.pyd
    │       │   │   ├── _mt19937.pyi
    │       │   │   ├── _pcg64.cp312-win_amd64.lib
    │       │   │   ├── _pcg64.cp312-win_amd64.pyd
    │       │   │   ├── _pcg64.pyi
    │       │   │   ├── _philox.cp312-win_amd64.lib
    │       │   │   ├── _philox.cp312-win_amd64.pyd
    │       │   │   ├── _philox.pyi
    │       │   │   ├── _pickle.py
    │       │   │   ├── _pickle.pyi
    │       │   │   ├── _sfc64.cp312-win_amd64.lib
    │       │   │   ├── _sfc64.cp312-win_amd64.pyd
    │       │   │   ├── _sfc64.pyi
    │       │   │   ├── bit_generator.cp312-win_amd64.lib
    │       │   │   ├── bit_generator.cp312-win_amd64.pyd
    │       │   │   ├── bit_generator.pxd
    │       │   │   ├── bit_generator.pyi
    │       │   │   ├── c_distributions.pxd
    │       │   │   ├── lib
    │       │   │   │   └── npyrandom.lib
    │       │   │   ├── mtrand.cp312-win_amd64.lib
    │       │   │   ├── mtrand.cp312-win_amd64.pyd
    │       │   │   ├── mtrand.pyi
    │       │   │   └── tests
    │       │   │       ├── __init__.py
    │       │   │       ├── data
    │       │   │       │   ├── __init__.py
    │       │   │       │   ├── generator_pcg64_np121.pkl.gz
    │       │   │       │   ├── generator_pcg64_np126.pkl.gz
    │       │   │       │   ├── mt19937-testset-1.csv
    │       │   │       │   ├── mt19937-testset-2.csv
    │       │   │       │   ├── pcg64-testset-1.csv
    │       │   │       │   ├── pcg64-testset-2.csv
    │       │   │       │   ├── pcg64dxsm-testset-1.csv
    │       │   │       │   ├── pcg64dxsm-testset-2.csv
    │       │   │       │   ├── philox-testset-1.csv
    │       │   │       │   ├── philox-testset-2.csv
    │       │   │       │   ├── sfc64-testset-1.csv
    │       │   │       │   ├── sfc64-testset-2.csv
    │       │   │       │   └── sfc64_np126.pkl.gz
    │       │   │       ├── test_direct.py
    │       │   │       ├── test_extending.py
    │       │   │       ├── test_generator_mt19937.py
    │       │   │       ├── test_generator_mt19937_regressions.py
    │       │   │       ├── test_random.py
    │       │   │       ├── test_randomstate.py
    │       │   │       ├── test_randomstate_regression.py
    │       │   │       ├── test_regression.py
    │       │   │       ├── test_seed_sequence.py
    │       │   │       └── test_smoke.py
    │       │   ├── rec
    │       │   │   ├── __init__.py
    │       │   │   └── __init__.pyi
    │       │   ├── strings
    │       │   │   ├── __init__.py
    │       │   │   └── __init__.pyi
    │       │   ├── testing
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── _private
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── __init__.pyi
    │       │   │   │   ├── extbuild.py
    │       │   │   │   ├── extbuild.pyi
    │       │   │   │   ├── utils.py
    │       │   │   │   └── utils.pyi
    │       │   │   ├── overrides.py
    │       │   │   ├── overrides.pyi
    │       │   │   ├── print_coercion_tables.py
    │       │   │   ├── print_coercion_tables.pyi
    │       │   │   └── tests
    │       │   │       ├── __init__.py
    │       │   │       └── test_utils.py
    │       │   ├── tests
    │       │   │   ├── __init__.py
    │       │   │   ├── test__all__.py
    │       │   │   ├── test_configtool.py
    │       │   │   ├── test_ctypeslib.py
    │       │   │   ├── test_lazyloading.py
    │       │   │   ├── test_matlib.py
    │       │   │   ├── test_numpy_config.py
    │       │   │   ├── test_numpy_version.py
    │       │   │   ├── test_public_api.py
    │       │   │   ├── test_reloading.py
    │       │   │   ├── test_scripts.py
    │       │   │   └── test_warnings.py
    │       │   ├── typing
    │       │   │   ├── __init__.py
    │       │   │   ├── __init__.pyi
    │       │   │   ├── mypy_plugin.py
    │       │   │   └── tests
    │       │   │       ├── __init__.py
    │       │   │       ├── data
    │       │   │       │   ├── fail
    │       │   │       │   │   ├── arithmetic.pyi
    │       │   │       │   │   ├── array_constructors.pyi
    │       │   │       │   │   ├── array_like.pyi
    │       │   │       │   │   ├── array_pad.pyi
    │       │   │       │   │   ├── arrayprint.pyi
    │       │   │       │   │   ├── arrayterator.pyi
    │       │   │       │   │   ├── bitwise_ops.pyi
    │       │   │       │   │   ├── char.pyi
    │       │   │       │   │   ├── chararray.pyi
    │       │   │       │   │   ├── comparisons.pyi
    │       │   │       │   │   ├── constants.pyi
    │       │   │       │   │   ├── datasource.pyi
    │       │   │       │   │   ├── dtype.pyi
    │       │   │       │   │   ├── einsumfunc.pyi
    │       │   │       │   │   ├── flatiter.pyi
    │       │   │       │   │   ├── fromnumeric.pyi
    │       │   │       │   │   ├── histograms.pyi
    │       │   │       │   │   ├── index_tricks.pyi
    │       │   │       │   │   ├── lib_function_base.pyi
    │       │   │       │   │   ├── lib_polynomial.pyi
    │       │   │       │   │   ├── lib_utils.pyi
    │       │   │       │   │   ├── lib_version.pyi
    │       │   │       │   │   ├── linalg.pyi
    │       │   │       │   │   ├── ma.pyi
    │       │   │       │   │   ├── memmap.pyi
    │       │   │       │   │   ├── modules.pyi
    │       │   │       │   │   ├── multiarray.pyi
    │       │   │       │   │   ├── ndarray.pyi
    │       │   │       │   │   ├── ndarray_misc.pyi
    │       │   │       │   │   ├── nditer.pyi
    │       │   │       │   │   ├── nested_sequence.pyi
    │       │   │       │   │   ├── npyio.pyi
    │       │   │       │   │   ├── numerictypes.pyi
    │       │   │       │   │   ├── random.pyi
    │       │   │       │   │   ├── rec.pyi
    │       │   │       │   │   ├── scalars.pyi
    │       │   │       │   │   ├── shape.pyi
    │       │   │       │   │   ├── shape_base.pyi
    │       │   │       │   │   ├── stride_tricks.pyi
    │       │   │       │   │   ├── strings.pyi
    │       │   │       │   │   ├── testing.pyi
    │       │   │       │   │   ├── twodim_base.pyi
    │       │   │       │   │   ├── type_check.pyi
    │       │   │       │   │   ├── ufunc_config.pyi
    │       │   │       │   │   ├── ufunclike.pyi
    │       │   │       │   │   ├── ufuncs.pyi
    │       │   │       │   │   └── warnings_and_errors.pyi
    │       │   │       │   ├── misc
    │       │   │       │   │   └── extended_precision.pyi
    │       │   │       │   ├── mypy.ini
    │       │   │       │   ├── pass
    │       │   │       │   │   ├── arithmetic.py
    │       │   │       │   │   ├── array_constructors.py
    │       │   │       │   │   ├── array_like.py
    │       │   │       │   │   ├── arrayprint.py
    │       │   │       │   │   ├── arrayterator.py
    │       │   │       │   │   ├── bitwise_ops.py
    │       │   │       │   │   ├── comparisons.py
    │       │   │       │   │   ├── dtype.py
    │       │   │       │   │   ├── einsumfunc.py
    │       │   │       │   │   ├── flatiter.py
    │       │   │       │   │   ├── fromnumeric.py
    │       │   │       │   │   ├── index_tricks.py
    │       │   │       │   │   ├── lib_user_array.py
    │       │   │       │   │   ├── lib_utils.py
    │       │   │       │   │   ├── lib_version.py
    │       │   │       │   │   ├── literal.py
    │       │   │       │   │   ├── ma.py
    │       │   │       │   │   ├── mod.py
    │       │   │       │   │   ├── modules.py
    │       │   │       │   │   ├── multiarray.py
    │       │   │       │   │   ├── ndarray_conversion.py
    │       │   │       │   │   ├── ndarray_misc.py
    │       │   │       │   │   ├── ndarray_shape_manipulation.py
    │       │   │       │   │   ├── nditer.py
    │       │   │       │   │   ├── numeric.py
    │       │   │       │   │   ├── numerictypes.py
    │       │   │       │   │   ├── random.py
    │       │   │       │   │   ├── recfunctions.py
    │       │   │       │   │   ├── scalars.py
    │       │   │       │   │   ├── shape.py
    │       │   │       │   │   ├── simple.py
    │       │   │       │   │   ├── ufunc_config.py
    │       │   │       │   │   ├── ufunclike.py
    │       │   │       │   │   ├── ufuncs.py
    │       │   │       │   │   └── warnings_and_errors.py
    │       │   │       │   └── reveal
    │       │   │       │       ├── arithmetic.pyi
    │       │   │       │       ├── array_api_info.pyi
    │       │   │       │       ├── array_constructors.pyi
    │       │   │       │       ├── arraypad.pyi
    │       │   │       │       ├── arrayprint.pyi
    │       │   │       │       ├── arraysetops.pyi
    │       │   │       │       ├── arrayterator.pyi
    │       │   │       │       ├── bitwise_ops.pyi
    │       │   │       │       ├── char.pyi
    │       │   │       │       ├── chararray.pyi
    │       │   │       │       ├── comparisons.pyi
    │       │   │       │       ├── constants.pyi
    │       │   │       │       ├── ctypeslib.pyi
    │       │   │       │       ├── datasource.pyi
    │       │   │       │       ├── dtype.pyi
    │       │   │       │       ├── einsumfunc.pyi
    │       │   │       │       ├── emath.pyi
    │       │   │       │       ├── fft.pyi
    │       │   │       │       ├── flatiter.pyi
    │       │   │       │       ├── fromnumeric.pyi
    │       │   │       │       ├── getlimits.pyi
    │       │   │       │       ├── histograms.pyi
    │       │   │       │       ├── index_tricks.pyi
    │       │   │       │       ├── lib_function_base.pyi
    │       │   │       │       ├── lib_polynomial.pyi
    │       │   │       │       ├── lib_utils.pyi
    │       │   │       │       ├── lib_version.pyi
    │       │   │       │       ├── linalg.pyi
    │       │   │       │       ├── ma.pyi
    │       │   │       │       ├── matrix.pyi
    │       │   │       │       ├── memmap.pyi
    │       │   │       │       ├── mod.pyi
    │       │   │       │       ├── modules.pyi
    │       │   │       │       ├── multiarray.pyi
    │       │   │       │       ├── nbit_base_example.pyi
    │       │   │       │       ├── ndarray_assignability.pyi
    │       │   │       │       ├── ndarray_conversion.pyi
    │       │   │       │       ├── ndarray_misc.pyi
    │       │   │       │       ├── ndarray_shape_manipulation.pyi
    │       │   │       │       ├── nditer.pyi
    │       │   │       │       ├── nested_sequence.pyi
    │       │   │       │       ├── npyio.pyi
    │       │   │       │       ├── numeric.pyi
    │       │   │       │       ├── numerictypes.pyi
    │       │   │       │       ├── polynomial_polybase.pyi
    │       │   │       │       ├── polynomial_polyutils.pyi
    │       │   │       │       ├── polynomial_series.pyi
    │       │   │       │       ├── random.pyi
    │       │   │       │       ├── rec.pyi
    │       │   │       │       ├── scalars.pyi
    │       │   │       │       ├── shape.pyi
    │       │   │       │       ├── shape_base.pyi
    │       │   │       │       ├── stride_tricks.pyi
    │       │   │       │       ├── strings.pyi
    │       │   │       │       ├── testing.pyi
    │       │   │       │       ├── twodim_base.pyi
    │       │   │       │       ├── type_check.pyi
    │       │   │       │       ├── ufunc_config.pyi
    │       │   │       │       ├── ufunclike.pyi
    │       │   │       │       ├── ufuncs.pyi
    │       │   │       │       └── warnings_and_errors.pyi
    │       │   │       ├── test_isfile.py
    │       │   │       ├── test_runtime.py
    │       │   │       └── test_typing.py
    │       │   ├── version.py
    │       │   └── version.pyi
    │       ├── numpy-2.4.3.dist-info
    │       │   ├── DELVEWHEEL
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   ├── entry_points.txt
    │       │   └── licenses
    │       │       ├── LICENSE.txt
    │       │       └── numpy
    │       │           ├── _core
    │       │           │   ├── include
    │       │           │   │   └── numpy
    │       │           │   │       └── libdivide
    │       │           │   │           └── LICENSE.txt
    │       │           │   └── src
    │       │           │       ├── common
    │       │           │       │   └── pythoncapi-compat
    │       │           │       │       └── COPYING
    │       │           │       ├── highway
    │       │           │       │   └── LICENSE
    │       │           │       ├── multiarray
    │       │           │       │   └── dragon4_LICENSE.txt
    │       │           │       ├── npysort
    │       │           │       │   └── x86-simd-sort
    │       │           │       │       └── LICENSE.md
    │       │           │       └── umath
    │       │           │           └── svml
    │       │           │               └── LICENSE
    │       │           ├── fft
    │       │           │   └── pocketfft
    │       │           │       └── LICENSE.md
    │       │           ├── linalg
    │       │           │   └── lapack_lite
    │       │           │       └── LICENSE.txt
    │       │           ├── ma
    │       │           │   └── LICENSE
    │       │           └── random
    │       │               ├── LICENSE.md
    │       │               └── src
    │       │                   ├── distributions
    │       │                   │   └── LICENSE.md
    │       │                   ├── mt19937
    │       │                   │   └── LICENSE.md
    │       │                   ├── pcg64
    │       │                   │   └── LICENSE.md
    │       │                   ├── philox
    │       │                   │   └── LICENSE.md
    │       │                   ├── sfc64
    │       │                   │   └── LICENSE.md
    │       │                   └── splitmix64
    │       │                       └── LICENSE.md
    │       ├── numpy.libs
    │       │   ├── libscipy_openblas64_-4bb64bb73b19ae7523581172b5c4a821.dll
    │       │   └── msvcp140-a4c2229bdc2a2a630acdc095b4d86008.dll
    │       ├── openpyxl
    │       │   ├── __init__.py
    │       │   ├── _constants.py
    │       │   ├── cell
    │       │   │   ├── __init__.py
    │       │   │   ├── _writer.py
    │       │   │   ├── cell.py
    │       │   │   ├── read_only.py
    │       │   │   ├── rich_text.py
    │       │   │   └── text.py
    │       │   ├── chart
    │       │   │   ├── _3d.py
    │       │   │   ├── __init__.py
    │       │   │   ├── _chart.py
    │       │   │   ├── area_chart.py
    │       │   │   ├── axis.py
    │       │   │   ├── bar_chart.py
    │       │   │   ├── bubble_chart.py
    │       │   │   ├── chartspace.py
    │       │   │   ├── data_source.py
    │       │   │   ├── descriptors.py
    │       │   │   ├── error_bar.py
    │       │   │   ├── label.py
    │       │   │   ├── layout.py
    │       │   │   ├── legend.py
    │       │   │   ├── line_chart.py
    │       │   │   ├── marker.py
    │       │   │   ├── picture.py
    │       │   │   ├── pie_chart.py
    │       │   │   ├── pivot.py
    │       │   │   ├── plotarea.py
    │       │   │   ├── print_settings.py
    │       │   │   ├── radar_chart.py
    │       │   │   ├── reader.py
    │       │   │   ├── reference.py
    │       │   │   ├── scatter_chart.py
    │       │   │   ├── series.py
    │       │   │   ├── series_factory.py
    │       │   │   ├── shapes.py
    │       │   │   ├── stock_chart.py
    │       │   │   ├── surface_chart.py
    │       │   │   ├── text.py
    │       │   │   ├── title.py
    │       │   │   ├── trendline.py
    │       │   │   └── updown_bars.py
    │       │   ├── chartsheet
    │       │   │   ├── __init__.py
    │       │   │   ├── chartsheet.py
    │       │   │   ├── custom.py
    │       │   │   ├── properties.py
    │       │   │   ├── protection.py
    │       │   │   ├── publish.py
    │       │   │   ├── relation.py
    │       │   │   └── views.py
    │       │   ├── comments
    │       │   │   ├── __init__.py
    │       │   │   ├── author.py
    │       │   │   ├── comment_sheet.py
    │       │   │   ├── comments.py
    │       │   │   └── shape_writer.py
    │       │   ├── compat
    │       │   │   ├── __init__.py
    │       │   │   ├── abc.py
    │       │   │   ├── numbers.py
    │       │   │   ├── product.py
    │       │   │   ├── singleton.py
    │       │   │   └── strings.py
    │       │   ├── descriptors
    │       │   │   ├── __init__.py
    │       │   │   ├── base.py
    │       │   │   ├── container.py
    │       │   │   ├── excel.py
    │       │   │   ├── namespace.py
    │       │   │   ├── nested.py
    │       │   │   ├── sequence.py
    │       │   │   ├── serialisable.py
    │       │   │   └── slots.py
    │       │   ├── drawing
    │       │   │   ├── __init__.py
    │       │   │   ├── colors.py
    │       │   │   ├── connector.py
    │       │   │   ├── drawing.py
    │       │   │   ├── effect.py
    │       │   │   ├── fill.py
    │       │   │   ├── geometry.py
    │       │   │   ├── graphic.py
    │       │   │   ├── image.py
    │       │   │   ├── line.py
    │       │   │   ├── picture.py
    │       │   │   ├── properties.py
    │       │   │   ├── relation.py
    │       │   │   ├── spreadsheet_drawing.py
    │       │   │   ├── text.py
    │       │   │   └── xdr.py
    │       │   ├── formatting
    │       │   │   ├── __init__.py
    │       │   │   ├── formatting.py
    │       │   │   └── rule.py
    │       │   ├── formula
    │       │   │   ├── __init__.py
    │       │   │   ├── tokenizer.py
    │       │   │   └── translate.py
    │       │   ├── packaging
    │       │   │   ├── __init__.py
    │       │   │   ├── core.py
    │       │   │   ├── custom.py
    │       │   │   ├── extended.py
    │       │   │   ├── interface.py
    │       │   │   ├── manifest.py
    │       │   │   ├── relationship.py
    │       │   │   └── workbook.py
    │       │   ├── pivot
    │       │   │   ├── __init__.py
    │       │   │   ├── cache.py
    │       │   │   ├── fields.py
    │       │   │   ├── record.py
    │       │   │   └── table.py
    │       │   ├── reader
    │       │   │   ├── __init__.py
    │       │   │   ├── drawings.py
    │       │   │   ├── excel.py
    │       │   │   ├── strings.py
    │       │   │   └── workbook.py
    │       │   ├── styles
    │       │   │   ├── __init__.py
    │       │   │   ├── alignment.py
    │       │   │   ├── borders.py
    │       │   │   ├── builtins.py
    │       │   │   ├── cell_style.py
    │       │   │   ├── colors.py
    │       │   │   ├── differential.py
    │       │   │   ├── fills.py
    │       │   │   ├── fonts.py
    │       │   │   ├── named_styles.py
    │       │   │   ├── numbers.py
    │       │   │   ├── protection.py
    │       │   │   ├── proxy.py
    │       │   │   ├── styleable.py
    │       │   │   ├── stylesheet.py
    │       │   │   └── table.py
    │       │   ├── utils
    │       │   │   ├── __init__.py
    │       │   │   ├── bound_dictionary.py
    │       │   │   ├── cell.py
    │       │   │   ├── dataframe.py
    │       │   │   ├── datetime.py
    │       │   │   ├── escape.py
    │       │   │   ├── exceptions.py
    │       │   │   ├── formulas.py
    │       │   │   ├── indexed_list.py
    │       │   │   ├── inference.py
    │       │   │   ├── protection.py
    │       │   │   └── units.py
    │       │   ├── workbook
    │       │   │   ├── __init__.py
    │       │   │   ├── _writer.py
    │       │   │   ├── child.py
    │       │   │   ├── defined_name.py
    │       │   │   ├── external_link
    │       │   │   │   ├── __init__.py
    │       │   │   │   └── external.py
    │       │   │   ├── external_reference.py
    │       │   │   ├── function_group.py
    │       │   │   ├── properties.py
    │       │   │   ├── protection.py
    │       │   │   ├── smart_tags.py
    │       │   │   ├── views.py
    │       │   │   ├── web.py
    │       │   │   └── workbook.py
    │       │   ├── worksheet
    │       │   │   ├── __init__.py
    │       │   │   ├── _read_only.py
    │       │   │   ├── _reader.py
    │       │   │   ├── _write_only.py
    │       │   │   ├── _writer.py
    │       │   │   ├── cell_range.py
    │       │   │   ├── cell_watch.py
    │       │   │   ├── controls.py
    │       │   │   ├── copier.py
    │       │   │   ├── custom.py
    │       │   │   ├── datavalidation.py
    │       │   │   ├── dimensions.py
    │       │   │   ├── drawing.py
    │       │   │   ├── errors.py
    │       │   │   ├── filters.py
    │       │   │   ├── formula.py
    │       │   │   ├── header_footer.py
    │       │   │   ├── hyperlink.py
    │       │   │   ├── merge.py
    │       │   │   ├── ole.py
    │       │   │   ├── page.py
    │       │   │   ├── pagebreak.py
    │       │   │   ├── picture.py
    │       │   │   ├── print_settings.py
    │       │   │   ├── properties.py
    │       │   │   ├── protection.py
    │       │   │   ├── related.py
    │       │   │   ├── scenario.py
    │       │   │   ├── smart_tag.py
    │       │   │   ├── table.py
    │       │   │   ├── views.py
    │       │   │   └── worksheet.py
    │       │   ├── writer
    │       │   │   ├── __init__.py
    │       │   │   ├── excel.py
    │       │   │   └── theme.py
    │       │   └── xml
    │       │       ├── __init__.py
    │       │       ├── constants.py
    │       │       └── functions.py
    │       ├── openpyxl-3.1.5.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENCE.rst
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   ├── WHEEL
    │       │   └── top_level.txt
    │       ├── ordered_set
    │       │   ├── __init__.py
    │       │   └── py.typed
    │       ├── ordered_set-4.1.0.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   └── WHEEL
    │       ├── packaging
    │       │   ├── __init__.py
    │       │   ├── _elffile.py
    │       │   ├── _manylinux.py
    │       │   ├── _musllinux.py
    │       │   ├── _parser.py
    │       │   ├── _structures.py
    │       │   ├── _tokenizer.py
    │       │   ├── licenses
    │       │   │   ├── __init__.py
    │       │   │   └── _spdx.py
    │       │   ├── markers.py
    │       │   ├── metadata.py
    │       │   ├── py.typed
    │       │   ├── pylock.py
    │       │   ├── requirements.py
    │       │   ├── specifiers.py
    │       │   ├── tags.py
    │       │   ├── utils.py
    │       │   └── version.py
    │       ├── packaging-26.0.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   └── licenses
    │       │       ├── LICENSE
    │       │       ├── LICENSE.APACHE
    │       │       └── LICENSE.BSD
    │       ├── pandas
    │       │   ├── __init__.py
    │       │   ├── _config
    │       │   │   ├── __init__.py
    │       │   │   ├── config.py
    │       │   │   ├── dates.py
    │       │   │   ├── display.py
    │       │   │   └── localization.py
    │       │   ├── _libs
    │       │   │   ├── __init__.py
    │       │   │   ├── _cyutility.cp312-win_amd64.lib
    │       │   │   ├── _cyutility.cp312-win_amd64.pyd
    │       │   │   ├── algos.cp312-win_amd64.lib
    │       │   │   ├── algos.cp312-win_amd64.pyd
    │       │   │   ├── algos.pyi
    │       │   │   ├── arrays.cp312-win_amd64.lib
    │       │   │   ├── arrays.cp312-win_amd64.pyd
    │       │   │   ├── arrays.pyi
    │       │   │   ├── byteswap.cp312-win_amd64.lib
    │       │   │   ├── byteswap.cp312-win_amd64.pyd
    │       │   │   ├── byteswap.pyi
    │       │   │   ├── groupby.cp312-win_amd64.lib
    │       │   │   ├── groupby.cp312-win_amd64.pyd
    │       │   │   ├── groupby.pyi
    │       │   │   ├── hashing.cp312-win_amd64.lib
    │       │   │   ├── hashing.cp312-win_amd64.pyd
    │       │   │   ├── hashing.pyi
    │       │   │   ├── hashtable.cp312-win_amd64.lib
    │       │   │   ├── hashtable.cp312-win_amd64.pyd
    │       │   │   ├── hashtable.pyi
    │       │   │   ├── index.cp312-win_amd64.lib
    │       │   │   ├── index.cp312-win_amd64.pyd
    │       │   │   ├── index.pyi
    │       │   │   ├── indexing.cp312-win_amd64.lib
    │       │   │   ├── indexing.cp312-win_amd64.pyd
    │       │   │   ├── indexing.pyi
    │       │   │   ├── internals.cp312-win_amd64.lib
    │       │   │   ├── internals.cp312-win_amd64.pyd
    │       │   │   ├── internals.pyi
    │       │   │   ├── interval.cp312-win_amd64.lib
    │       │   │   ├── interval.cp312-win_amd64.pyd
    │       │   │   ├── interval.pyi
    │       │   │   ├── join.cp312-win_amd64.lib
    │       │   │   ├── join.cp312-win_amd64.pyd
    │       │   │   ├── join.pyi
    │       │   │   ├── json.cp312-win_amd64.lib
    │       │   │   ├── json.cp312-win_amd64.pyd
    │       │   │   ├── json.pyi
    │       │   │   ├── lib.cp312-win_amd64.lib
    │       │   │   ├── lib.cp312-win_amd64.pyd
    │       │   │   ├── lib.pyi
    │       │   │   ├── missing.cp312-win_amd64.lib
    │       │   │   ├── missing.cp312-win_amd64.pyd
    │       │   │   ├── missing.pyi
    │       │   │   ├── ops.cp312-win_amd64.lib
    │       │   │   ├── ops.cp312-win_amd64.pyd
    │       │   │   ├── ops.pyi
    │       │   │   ├── ops_dispatch.cp312-win_amd64.lib
    │       │   │   ├── ops_dispatch.cp312-win_amd64.pyd
    │       │   │   ├── ops_dispatch.pyi
    │       │   │   ├── pandas_datetime.cp312-win_amd64.lib
    │       │   │   ├── pandas_datetime.cp312-win_amd64.pyd
    │       │   │   ├── pandas_parser.cp312-win_amd64.lib
    │       │   │   ├── pandas_parser.cp312-win_amd64.pyd
    │       │   │   ├── parsers.cp312-win_amd64.lib
    │       │   │   ├── parsers.cp312-win_amd64.pyd
    │       │   │   ├── parsers.pyi
    │       │   │   ├── properties.cp312-win_amd64.lib
    │       │   │   ├── properties.cp312-win_amd64.pyd
    │       │   │   ├── properties.pyi
    │       │   │   ├── reshape.cp312-win_amd64.lib
    │       │   │   ├── reshape.cp312-win_amd64.pyd
    │       │   │   ├── reshape.pyi
    │       │   │   ├── sas.cp312-win_amd64.lib
    │       │   │   ├── sas.cp312-win_amd64.pyd
    │       │   │   ├── sas.pyi
    │       │   │   ├── sparse.cp312-win_amd64.lib
    │       │   │   ├── sparse.cp312-win_amd64.pyd
    │       │   │   ├── sparse.pyi
    │       │   │   ├── testing.cp312-win_amd64.lib
    │       │   │   ├── testing.cp312-win_amd64.pyd
    │       │   │   ├── testing.pyi
    │       │   │   ├── tslib.cp312-win_amd64.lib
    │       │   │   ├── tslib.cp312-win_amd64.pyd
    │       │   │   ├── tslib.pyi
    │       │   │   ├── tslibs
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── base.cp312-win_amd64.lib
    │       │   │   │   ├── base.cp312-win_amd64.pyd
    │       │   │   │   ├── ccalendar.cp312-win_amd64.lib
    │       │   │   │   ├── ccalendar.cp312-win_amd64.pyd
    │       │   │   │   ├── ccalendar.pyi
    │       │   │   │   ├── conversion.cp312-win_amd64.lib
    │       │   │   │   ├── conversion.cp312-win_amd64.pyd
    │       │   │   │   ├── conversion.pyi
    │       │   │   │   ├── dtypes.cp312-win_amd64.lib
    │       │   │   │   ├── dtypes.cp312-win_amd64.pyd
    │       │   │   │   ├── dtypes.pyi
    │       │   │   │   ├── fields.cp312-win_amd64.lib
    │       │   │   │   ├── fields.cp312-win_amd64.pyd
    │       │   │   │   ├── fields.pyi
    │       │   │   │   ├── nattype.cp312-win_amd64.lib
    │       │   │   │   ├── nattype.cp312-win_amd64.pyd
    │       │   │   │   ├── nattype.pyi
    │       │   │   │   ├── np_datetime.cp312-win_amd64.lib
    │       │   │   │   ├── np_datetime.cp312-win_amd64.pyd
    │       │   │   │   ├── np_datetime.pyi
    │       │   │   │   ├── offsets.cp312-win_amd64.lib
    │       │   │   │   ├── offsets.cp312-win_amd64.pyd
    │       │   │   │   ├── offsets.pyi
    │       │   │   │   ├── parsing.cp312-win_amd64.lib
    │       │   │   │   ├── parsing.cp312-win_amd64.pyd
    │       │   │   │   ├── parsing.pyi
    │       │   │   │   ├── period.cp312-win_amd64.lib
    │       │   │   │   ├── period.cp312-win_amd64.pyd
    │       │   │   │   ├── period.pyi
    │       │   │   │   ├── strptime.cp312-win_amd64.lib
    │       │   │   │   ├── strptime.cp312-win_amd64.pyd
    │       │   │   │   ├── strptime.pyi
    │       │   │   │   ├── timedeltas.cp312-win_amd64.lib
    │       │   │   │   ├── timedeltas.cp312-win_amd64.pyd
    │       │   │   │   ├── timedeltas.pyi
    │       │   │   │   ├── timestamps.cp312-win_amd64.lib
    │       │   │   │   ├── timestamps.cp312-win_amd64.pyd
    │       │   │   │   ├── timestamps.pyi
    │       │   │   │   ├── timezones.cp312-win_amd64.lib
    │       │   │   │   ├── timezones.cp312-win_amd64.pyd
    │       │   │   │   ├── timezones.pyi
    │       │   │   │   ├── tzconversion.cp312-win_amd64.lib
    │       │   │   │   ├── tzconversion.cp312-win_amd64.pyd
    │       │   │   │   ├── tzconversion.pyi
    │       │   │   │   ├── vectorized.cp312-win_amd64.lib
    │       │   │   │   ├── vectorized.cp312-win_amd64.pyd
    │       │   │   │   └── vectorized.pyi
    │       │   │   ├── window
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── aggregations.cp312-win_amd64.lib
    │       │   │   │   ├── aggregations.cp312-win_amd64.pyd
    │       │   │   │   ├── aggregations.pyi
    │       │   │   │   ├── indexers.cp312-win_amd64.lib
    │       │   │   │   ├── indexers.cp312-win_amd64.pyd
    │       │   │   │   └── indexers.pyi
    │       │   │   ├── writers.cp312-win_amd64.lib
    │       │   │   ├── writers.cp312-win_amd64.pyd
    │       │   │   └── writers.pyi
    │       │   ├── _testing
    │       │   │   ├── __init__.py
    │       │   │   ├── _hypothesis.py
    │       │   │   ├── _io.py
    │       │   │   ├── _warnings.py
    │       │   │   ├── asserters.py
    │       │   │   ├── compat.py
    │       │   │   └── contexts.py
    │       │   ├── _typing.py
    │       │   ├── _version.py
    │       │   ├── _version_meson.py
    │       │   ├── api
    │       │   │   ├── __init__.py
    │       │   │   ├── executors
    │       │   │   │   └── __init__.py
    │       │   │   ├── extensions
    │       │   │   │   └── __init__.py
    │       │   │   ├── indexers
    │       │   │   │   └── __init__.py
    │       │   │   ├── interchange
    │       │   │   │   └── __init__.py
    │       │   │   ├── internals.py
    │       │   │   ├── types
    │       │   │   │   └── __init__.py
    │       │   │   └── typing
    │       │   │       ├── __init__.py
    │       │   │       └── aliases.py
    │       │   ├── arrays
    │       │   │   └── __init__.py
    │       │   ├── compat
    │       │   │   ├── __init__.py
    │       │   │   ├── _constants.py
    │       │   │   ├── _optional.py
    │       │   │   ├── numpy
    │       │   │   │   ├── __init__.py
    │       │   │   │   └── function.py
    │       │   │   ├── pickle_compat.py
    │       │   │   └── pyarrow.py
    │       │   ├── conftest.py
    │       │   ├── core
    │       │   │   ├── __init__.py
    │       │   │   ├── _numba
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── executor.py
    │       │   │   │   ├── extensions.py
    │       │   │   │   └── kernels
    │       │   │   │       ├── __init__.py
    │       │   │   │       ├── mean_.py
    │       │   │   │       ├── min_max_.py
    │       │   │   │       ├── shared.py
    │       │   │   │       ├── sum_.py
    │       │   │   │       └── var_.py
    │       │   │   ├── accessor.py
    │       │   │   ├── algorithms.py
    │       │   │   ├── api.py
    │       │   │   ├── apply.py
    │       │   │   ├── array_algos
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── datetimelike_accumulations.py
    │       │   │   │   ├── masked_accumulations.py
    │       │   │   │   ├── masked_reductions.py
    │       │   │   │   ├── putmask.py
    │       │   │   │   ├── quantile.py
    │       │   │   │   ├── replace.py
    │       │   │   │   ├── take.py
    │       │   │   │   └── transforms.py
    │       │   │   ├── arraylike.py
    │       │   │   ├── arrays
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _arrow_string_mixins.py
    │       │   │   │   ├── _mixins.py
    │       │   │   │   ├── _ranges.py
    │       │   │   │   ├── _utils.py
    │       │   │   │   ├── arrow
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── _arrow_utils.py
    │       │   │   │   │   ├── accessors.py
    │       │   │   │   │   ├── array.py
    │       │   │   │   │   └── extension_types.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── boolean.py
    │       │   │   │   ├── categorical.py
    │       │   │   │   ├── datetimelike.py
    │       │   │   │   ├── datetimes.py
    │       │   │   │   ├── floating.py
    │       │   │   │   ├── integer.py
    │       │   │   │   ├── interval.py
    │       │   │   │   ├── masked.py
    │       │   │   │   ├── numeric.py
    │       │   │   │   ├── numpy_.py
    │       │   │   │   ├── period.py
    │       │   │   │   ├── sparse
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── accessor.py
    │       │   │   │   │   ├── array.py
    │       │   │   │   │   └── scipy_sparse.py
    │       │   │   │   ├── string_.py
    │       │   │   │   ├── string_arrow.py
    │       │   │   │   └── timedeltas.py
    │       │   │   ├── base.py
    │       │   │   ├── col.py
    │       │   │   ├── common.py
    │       │   │   ├── computation
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── align.py
    │       │   │   │   ├── api.py
    │       │   │   │   ├── check.py
    │       │   │   │   ├── common.py
    │       │   │   │   ├── engines.py
    │       │   │   │   ├── eval.py
    │       │   │   │   ├── expr.py
    │       │   │   │   ├── expressions.py
    │       │   │   │   ├── ops.py
    │       │   │   │   ├── parsing.py
    │       │   │   │   ├── pytables.py
    │       │   │   │   └── scope.py
    │       │   │   ├── config_init.py
    │       │   │   ├── construction.py
    │       │   │   ├── dtypes
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── api.py
    │       │   │   │   ├── astype.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── cast.py
    │       │   │   │   ├── common.py
    │       │   │   │   ├── concat.py
    │       │   │   │   ├── dtypes.py
    │       │   │   │   ├── generic.py
    │       │   │   │   ├── inference.py
    │       │   │   │   └── missing.py
    │       │   │   ├── flags.py
    │       │   │   ├── frame.py
    │       │   │   ├── generic.py
    │       │   │   ├── groupby
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── categorical.py
    │       │   │   │   ├── generic.py
    │       │   │   │   ├── groupby.py
    │       │   │   │   ├── grouper.py
    │       │   │   │   ├── indexing.py
    │       │   │   │   ├── numba_.py
    │       │   │   │   └── ops.py
    │       │   │   ├── indexers
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── objects.py
    │       │   │   │   └── utils.py
    │       │   │   ├── indexes
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── accessors.py
    │       │   │   │   ├── api.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── category.py
    │       │   │   │   ├── datetimelike.py
    │       │   │   │   ├── datetimes.py
    │       │   │   │   ├── extension.py
    │       │   │   │   ├── frozen.py
    │       │   │   │   ├── interval.py
    │       │   │   │   ├── multi.py
    │       │   │   │   ├── period.py
    │       │   │   │   ├── range.py
    │       │   │   │   └── timedeltas.py
    │       │   │   ├── indexing.py
    │       │   │   ├── interchange
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── buffer.py
    │       │   │   │   ├── column.py
    │       │   │   │   ├── dataframe.py
    │       │   │   │   ├── dataframe_protocol.py
    │       │   │   │   ├── from_dataframe.py
    │       │   │   │   └── utils.py
    │       │   │   ├── internals
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── api.py
    │       │   │   │   ├── blocks.py
    │       │   │   │   ├── concat.py
    │       │   │   │   ├── construction.py
    │       │   │   │   ├── managers.py
    │       │   │   │   └── ops.py
    │       │   │   ├── methods
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── describe.py
    │       │   │   │   ├── selectn.py
    │       │   │   │   └── to_dict.py
    │       │   │   ├── missing.py
    │       │   │   ├── nanops.py
    │       │   │   ├── ops
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── array_ops.py
    │       │   │   │   ├── common.py
    │       │   │   │   ├── dispatch.py
    │       │   │   │   ├── docstrings.py
    │       │   │   │   ├── invalid.py
    │       │   │   │   ├── mask_ops.py
    │       │   │   │   └── missing.py
    │       │   │   ├── resample.py
    │       │   │   ├── reshape
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── api.py
    │       │   │   │   ├── concat.py
    │       │   │   │   ├── encoding.py
    │       │   │   │   ├── melt.py
    │       │   │   │   ├── merge.py
    │       │   │   │   ├── pivot.py
    │       │   │   │   ├── reshape.py
    │       │   │   │   └── tile.py
    │       │   │   ├── roperator.py
    │       │   │   ├── sample.py
    │       │   │   ├── series.py
    │       │   │   ├── shared_docs.py
    │       │   │   ├── sorting.py
    │       │   │   ├── sparse
    │       │   │   │   ├── __init__.py
    │       │   │   │   └── api.py
    │       │   │   ├── strings
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── accessor.py
    │       │   │   │   └── object_array.py
    │       │   │   ├── tools
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── datetimes.py
    │       │   │   │   ├── numeric.py
    │       │   │   │   ├── timedeltas.py
    │       │   │   │   └── times.py
    │       │   │   ├── util
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── hashing.py
    │       │   │   │   └── numba_.py
    │       │   │   └── window
    │       │   │       ├── __init__.py
    │       │   │       ├── common.py
    │       │   │       ├── doc.py
    │       │   │       ├── ewm.py
    │       │   │       ├── expanding.py
    │       │   │       ├── numba_.py
    │       │   │       ├── online.py
    │       │   │       └── rolling.py
    │       │   ├── errors
    │       │   │   ├── __init__.py
    │       │   │   └── cow.py
    │       │   ├── io
    │       │   │   ├── __init__.py
    │       │   │   ├── _util.py
    │       │   │   ├── api.py
    │       │   │   ├── clipboard
    │       │   │   │   └── __init__.py
    │       │   │   ├── clipboards.py
    │       │   │   ├── common.py
    │       │   │   ├── excel
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _base.py
    │       │   │   │   ├── _calamine.py
    │       │   │   │   ├── _odfreader.py
    │       │   │   │   ├── _odswriter.py
    │       │   │   │   ├── _openpyxl.py
    │       │   │   │   ├── _pyxlsb.py
    │       │   │   │   ├── _util.py
    │       │   │   │   ├── _xlrd.py
    │       │   │   │   └── _xlsxwriter.py
    │       │   │   ├── feather_format.py
    │       │   │   ├── formats
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _color_data.py
    │       │   │   │   ├── console.py
    │       │   │   │   ├── css.py
    │       │   │   │   ├── csvs.py
    │       │   │   │   ├── excel.py
    │       │   │   │   ├── format.py
    │       │   │   │   ├── html.py
    │       │   │   │   ├── info.py
    │       │   │   │   ├── printing.py
    │       │   │   │   ├── string.py
    │       │   │   │   ├── style.py
    │       │   │   │   ├── style_render.py
    │       │   │   │   ├── templates
    │       │   │   │   │   ├── html.tpl
    │       │   │   │   │   ├── html_style.tpl
    │       │   │   │   │   ├── html_table.tpl
    │       │   │   │   │   ├── latex.tpl
    │       │   │   │   │   ├── latex_longtable.tpl
    │       │   │   │   │   ├── latex_table.tpl
    │       │   │   │   │   ├── string.tpl
    │       │   │   │   │   └── typst.tpl
    │       │   │   │   └── xml.py
    │       │   │   ├── html.py
    │       │   │   ├── iceberg.py
    │       │   │   ├── json
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _json.py
    │       │   │   │   ├── _normalize.py
    │       │   │   │   └── _table_schema.py
    │       │   │   ├── orc.py
    │       │   │   ├── parquet.py
    │       │   │   ├── parsers
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── arrow_parser_wrapper.py
    │       │   │   │   ├── base_parser.py
    │       │   │   │   ├── c_parser_wrapper.py
    │       │   │   │   ├── python_parser.py
    │       │   │   │   └── readers.py
    │       │   │   ├── pickle.py
    │       │   │   ├── pytables.py
    │       │   │   ├── sas
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── sas7bdat.py
    │       │   │   │   ├── sas_constants.py
    │       │   │   │   ├── sas_xport.py
    │       │   │   │   └── sasreader.py
    │       │   │   ├── spss.py
    │       │   │   ├── sql.py
    │       │   │   ├── stata.py
    │       │   │   └── xml.py
    │       │   ├── plotting
    │       │   │   ├── __init__.py
    │       │   │   ├── _core.py
    │       │   │   ├── _matplotlib
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── boxplot.py
    │       │   │   │   ├── converter.py
    │       │   │   │   ├── core.py
    │       │   │   │   ├── groupby.py
    │       │   │   │   ├── hist.py
    │       │   │   │   ├── misc.py
    │       │   │   │   ├── style.py
    │       │   │   │   ├── timeseries.py
    │       │   │   │   └── tools.py
    │       │   │   └── _misc.py
    │       │   ├── pyproject.toml
    │       │   ├── testing.py
    │       │   ├── tests
    │       │   │   ├── __init__.py
    │       │   │   ├── api
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── test_api.py
    │       │   │   │   └── test_types.py
    │       │   │   ├── apply
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── common.py
    │       │   │   │   ├── conftest.py
    │       │   │   │   ├── test_frame_apply.py
    │       │   │   │   ├── test_frame_apply_relabeling.py
    │       │   │   │   ├── test_frame_transform.py
    │       │   │   │   ├── test_invalid_arg.py
    │       │   │   │   ├── test_numba.py
    │       │   │   │   ├── test_series_apply.py
    │       │   │   │   ├── test_series_apply_relabeling.py
    │       │   │   │   ├── test_series_transform.py
    │       │   │   │   └── test_str.py
    │       │   │   ├── arithmetic
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── common.py
    │       │   │   │   ├── conftest.py
    │       │   │   │   ├── test_array_ops.py
    │       │   │   │   ├── test_bool.py
    │       │   │   │   ├── test_categorical.py
    │       │   │   │   ├── test_datetime64.py
    │       │   │   │   ├── test_interval.py
    │       │   │   │   ├── test_numeric.py
    │       │   │   │   ├── test_object.py
    │       │   │   │   ├── test_period.py
    │       │   │   │   ├── test_string.py
    │       │   │   │   └── test_timedelta64.py
    │       │   │   ├── arrays
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── boolean
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_arithmetic.py
    │       │   │   │   │   ├── test_astype.py
    │       │   │   │   │   ├── test_comparison.py
    │       │   │   │   │   ├── test_construction.py
    │       │   │   │   │   ├── test_function.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_logical.py
    │       │   │   │   │   ├── test_ops.py
    │       │   │   │   │   ├── test_reduction.py
    │       │   │   │   │   └── test_repr.py
    │       │   │   │   ├── categorical
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_algos.py
    │       │   │   │   │   ├── test_analytics.py
    │       │   │   │   │   ├── test_api.py
    │       │   │   │   │   ├── test_astype.py
    │       │   │   │   │   ├── test_constructors.py
    │       │   │   │   │   ├── test_dtypes.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_map.py
    │       │   │   │   │   ├── test_missing.py
    │       │   │   │   │   ├── test_operators.py
    │       │   │   │   │   ├── test_replace.py
    │       │   │   │   │   ├── test_repr.py
    │       │   │   │   │   ├── test_sorting.py
    │       │   │   │   │   ├── test_subclass.py
    │       │   │   │   │   ├── test_take.py
    │       │   │   │   │   └── test_warnings.py
    │       │   │   │   ├── datetimes
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_constructors.py
    │       │   │   │   │   ├── test_cumulative.py
    │       │   │   │   │   └── test_reductions.py
    │       │   │   │   ├── floating
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── conftest.py
    │       │   │   │   │   ├── test_arithmetic.py
    │       │   │   │   │   ├── test_astype.py
    │       │   │   │   │   ├── test_comparison.py
    │       │   │   │   │   ├── test_concat.py
    │       │   │   │   │   ├── test_construction.py
    │       │   │   │   │   ├── test_contains.py
    │       │   │   │   │   ├── test_function.py
    │       │   │   │   │   ├── test_repr.py
    │       │   │   │   │   └── test_to_numpy.py
    │       │   │   │   ├── integer
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── conftest.py
    │       │   │   │   │   ├── test_arithmetic.py
    │       │   │   │   │   ├── test_comparison.py
    │       │   │   │   │   ├── test_concat.py
    │       │   │   │   │   ├── test_construction.py
    │       │   │   │   │   ├── test_dtypes.py
    │       │   │   │   │   ├── test_function.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_reduction.py
    │       │   │   │   │   └── test_repr.py
    │       │   │   │   ├── interval
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_astype.py
    │       │   │   │   │   ├── test_formats.py
    │       │   │   │   │   ├── test_interval.py
    │       │   │   │   │   ├── test_interval_pyarrow.py
    │       │   │   │   │   └── test_overlaps.py
    │       │   │   │   ├── masked
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_arithmetic.py
    │       │   │   │   │   ├── test_arrow_compat.py
    │       │   │   │   │   ├── test_function.py
    │       │   │   │   │   └── test_indexing.py
    │       │   │   │   ├── masked_shared.py
    │       │   │   │   ├── numpy_
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   └── test_numpy.py
    │       │   │   │   ├── period
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_arrow_compat.py
    │       │   │   │   │   ├── test_astype.py
    │       │   │   │   │   ├── test_constructors.py
    │       │   │   │   │   └── test_reductions.py
    │       │   │   │   ├── sparse
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_accessor.py
    │       │   │   │   │   ├── test_arithmetics.py
    │       │   │   │   │   ├── test_array.py
    │       │   │   │   │   ├── test_astype.py
    │       │   │   │   │   ├── test_combine_concat.py
    │       │   │   │   │   ├── test_constructors.py
    │       │   │   │   │   ├── test_dtype.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_libsparse.py
    │       │   │   │   │   ├── test_reductions.py
    │       │   │   │   │   └── test_unary.py
    │       │   │   │   ├── string_
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_concat.py
    │       │   │   │   │   ├── test_string.py
    │       │   │   │   │   └── test_string_arrow.py
    │       │   │   │   ├── test_array.py
    │       │   │   │   ├── test_datetimelike.py
    │       │   │   │   ├── test_datetimes.py
    │       │   │   │   ├── test_ndarray_backed.py
    │       │   │   │   ├── test_period.py
    │       │   │   │   ├── test_timedeltas.py
    │       │   │   │   └── timedeltas
    │       │   │   │       ├── __init__.py
    │       │   │   │       ├── test_constructors.py
    │       │   │   │       ├── test_cumulative.py
    │       │   │   │       └── test_reductions.py
    │       │   │   ├── base
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── common.py
    │       │   │   │   ├── test_constructors.py
    │       │   │   │   ├── test_conversion.py
    │       │   │   │   ├── test_fillna.py
    │       │   │   │   ├── test_misc.py
    │       │   │   │   ├── test_transpose.py
    │       │   │   │   ├── test_unique.py
    │       │   │   │   └── test_value_counts.py
    │       │   │   ├── computation
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── test_compat.py
    │       │   │   │   └── test_eval.py
    │       │   │   ├── config
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── test_config.py
    │       │   │   │   └── test_localization.py
    │       │   │   ├── construction
    │       │   │   │   ├── __init__.py
    │       │   │   │   └── test_extract_array.py
    │       │   │   ├── copy_view
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── index
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_datetimeindex.py
    │       │   │   │   │   ├── test_index.py
    │       │   │   │   │   ├── test_intervalindex.py
    │       │   │   │   │   ├── test_periodindex.py
    │       │   │   │   │   └── test_timedeltaindex.py
    │       │   │   │   ├── test_array.py
    │       │   │   │   ├── test_astype.py
    │       │   │   │   ├── test_chained_assignment_deprecation.py
    │       │   │   │   ├── test_clip.py
    │       │   │   │   ├── test_constructors.py
    │       │   │   │   ├── test_copy_deprecation.py
    │       │   │   │   ├── test_core_functionalities.py
    │       │   │   │   ├── test_functions.py
    │       │   │   │   ├── test_indexing.py
    │       │   │   │   ├── test_internals.py
    │       │   │   │   ├── test_interp_fillna.py
    │       │   │   │   ├── test_methods.py
    │       │   │   │   ├── test_replace.py
    │       │   │   │   ├── test_setitem.py
    │       │   │   │   ├── test_util.py
    │       │   │   │   └── util.py
    │       │   │   ├── dtypes
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── cast
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_box_unbox.py
    │       │   │   │   │   ├── test_can_hold_element.py
    │       │   │   │   │   ├── test_construct_from_scalar.py
    │       │   │   │   │   ├── test_construct_ndarray.py
    │       │   │   │   │   ├── test_construct_object_arr.py
    │       │   │   │   │   ├── test_dict_compat.py
    │       │   │   │   │   ├── test_downcast.py
    │       │   │   │   │   ├── test_find_common_type.py
    │       │   │   │   │   ├── test_infer_datetimelike.py
    │       │   │   │   │   ├── test_infer_dtype.py
    │       │   │   │   │   └── test_promote.py
    │       │   │   │   ├── test_common.py
    │       │   │   │   ├── test_concat.py
    │       │   │   │   ├── test_dtypes.py
    │       │   │   │   ├── test_generic.py
    │       │   │   │   ├── test_inference.py
    │       │   │   │   └── test_missing.py
    │       │   │   ├── extension
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── array_with_attr
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── array.py
    │       │   │   │   │   └── test_array_with_attr.py
    │       │   │   │   ├── base
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── accumulate.py
    │       │   │   │   │   ├── base.py
    │       │   │   │   │   ├── casting.py
    │       │   │   │   │   ├── constructors.py
    │       │   │   │   │   ├── dim2.py
    │       │   │   │   │   ├── dtype.py
    │       │   │   │   │   ├── getitem.py
    │       │   │   │   │   ├── groupby.py
    │       │   │   │   │   ├── index.py
    │       │   │   │   │   ├── interface.py
    │       │   │   │   │   ├── io.py
    │       │   │   │   │   ├── methods.py
    │       │   │   │   │   ├── missing.py
    │       │   │   │   │   ├── ops.py
    │       │   │   │   │   ├── printing.py
    │       │   │   │   │   ├── reduce.py
    │       │   │   │   │   ├── reshaping.py
    │       │   │   │   │   └── setitem.py
    │       │   │   │   ├── conftest.py
    │       │   │   │   ├── date
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   └── array.py
    │       │   │   │   ├── decimal
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── array.py
    │       │   │   │   │   └── test_decimal.py
    │       │   │   │   ├── json
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── array.py
    │       │   │   │   │   └── test_json.py
    │       │   │   │   ├── list
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── array.py
    │       │   │   │   │   └── test_list.py
    │       │   │   │   ├── test_arrow.py
    │       │   │   │   ├── test_categorical.py
    │       │   │   │   ├── test_common.py
    │       │   │   │   ├── test_datetime.py
    │       │   │   │   ├── test_extension.py
    │       │   │   │   ├── test_interval.py
    │       │   │   │   ├── test_masked.py
    │       │   │   │   ├── test_numpy.py
    │       │   │   │   ├── test_period.py
    │       │   │   │   ├── test_sparse.py
    │       │   │   │   ├── test_string.py
    │       │   │   │   └── uuid
    │       │   │   │       ├── __init__.py
    │       │   │   │       └── test_uuid.py
    │       │   │   ├── frame
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── common.py
    │       │   │   │   ├── conftest.py
    │       │   │   │   ├── constructors
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_from_dict.py
    │       │   │   │   │   └── test_from_records.py
    │       │   │   │   ├── indexing
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_coercion.py
    │       │   │   │   │   ├── test_delitem.py
    │       │   │   │   │   ├── test_get.py
    │       │   │   │   │   ├── test_get_value.py
    │       │   │   │   │   ├── test_getitem.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_insert.py
    │       │   │   │   │   ├── test_mask.py
    │       │   │   │   │   ├── test_set_value.py
    │       │   │   │   │   ├── test_setitem.py
    │       │   │   │   │   ├── test_take.py
    │       │   │   │   │   ├── test_where.py
    │       │   │   │   │   └── test_xs.py
    │       │   │   │   ├── methods
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_add_prefix_suffix.py
    │       │   │   │   │   ├── test_align.py
    │       │   │   │   │   ├── test_asfreq.py
    │       │   │   │   │   ├── test_asof.py
    │       │   │   │   │   ├── test_assign.py
    │       │   │   │   │   ├── test_astype.py
    │       │   │   │   │   ├── test_at_time.py
    │       │   │   │   │   ├── test_between_time.py
    │       │   │   │   │   ├── test_clip.py
    │       │   │   │   │   ├── test_combine.py
    │       │   │   │   │   ├── test_combine_first.py
    │       │   │   │   │   ├── test_compare.py
    │       │   │   │   │   ├── test_convert_dtypes.py
    │       │   │   │   │   ├── test_copy.py
    │       │   │   │   │   ├── test_count.py
    │       │   │   │   │   ├── test_cov_corr.py
    │       │   │   │   │   ├── test_describe.py
    │       │   │   │   │   ├── test_diff.py
    │       │   │   │   │   ├── test_dot.py
    │       │   │   │   │   ├── test_drop.py
    │       │   │   │   │   ├── test_drop_duplicates.py
    │       │   │   │   │   ├── test_droplevel.py
    │       │   │   │   │   ├── test_dropna.py
    │       │   │   │   │   ├── test_dtypes.py
    │       │   │   │   │   ├── test_duplicated.py
    │       │   │   │   │   ├── test_equals.py
    │       │   │   │   │   ├── test_explode.py
    │       │   │   │   │   ├── test_fillna.py
    │       │   │   │   │   ├── test_filter.py
    │       │   │   │   │   ├── test_first_valid_index.py
    │       │   │   │   │   ├── test_get_numeric_data.py
    │       │   │   │   │   ├── test_head_tail.py
    │       │   │   │   │   ├── test_infer_objects.py
    │       │   │   │   │   ├── test_info.py
    │       │   │   │   │   ├── test_interpolate.py
    │       │   │   │   │   ├── test_is_homogeneous_dtype.py
    │       │   │   │   │   ├── test_isetitem.py
    │       │   │   │   │   ├── test_isin.py
    │       │   │   │   │   ├── test_iterrows.py
    │       │   │   │   │   ├── test_join.py
    │       │   │   │   │   ├── test_map.py
    │       │   │   │   │   ├── test_matmul.py
    │       │   │   │   │   ├── test_nlargest.py
    │       │   │   │   │   ├── test_pct_change.py
    │       │   │   │   │   ├── test_pipe.py
    │       │   │   │   │   ├── test_pop.py
    │       │   │   │   │   ├── test_quantile.py
    │       │   │   │   │   ├── test_rank.py
    │       │   │   │   │   ├── test_reindex.py
    │       │   │   │   │   ├── test_reindex_like.py
    │       │   │   │   │   ├── test_rename.py
    │       │   │   │   │   ├── test_rename_axis.py
    │       │   │   │   │   ├── test_reorder_levels.py
    │       │   │   │   │   ├── test_replace.py
    │       │   │   │   │   ├── test_reset_index.py
    │       │   │   │   │   ├── test_round.py
    │       │   │   │   │   ├── test_sample.py
    │       │   │   │   │   ├── test_select_dtypes.py
    │       │   │   │   │   ├── test_set_axis.py
    │       │   │   │   │   ├── test_set_index.py
    │       │   │   │   │   ├── test_shift.py
    │       │   │   │   │   ├── test_size.py
    │       │   │   │   │   ├── test_sort_index.py
    │       │   │   │   │   ├── test_sort_values.py
    │       │   │   │   │   ├── test_swaplevel.py
    │       │   │   │   │   ├── test_to_csv.py
    │       │   │   │   │   ├── test_to_dict.py
    │       │   │   │   │   ├── test_to_dict_of_blocks.py
    │       │   │   │   │   ├── test_to_numpy.py
    │       │   │   │   │   ├── test_to_period.py
    │       │   │   │   │   ├── test_to_records.py
    │       │   │   │   │   ├── test_to_timestamp.py
    │       │   │   │   │   ├── test_transpose.py
    │       │   │   │   │   ├── test_truncate.py
    │       │   │   │   │   ├── test_tz_convert.py
    │       │   │   │   │   ├── test_tz_localize.py
    │       │   │   │   │   ├── test_update.py
    │       │   │   │   │   ├── test_value_counts.py
    │       │   │   │   │   └── test_values.py
    │       │   │   │   ├── test_alter_axes.py
    │       │   │   │   ├── test_api.py
    │       │   │   │   ├── test_arithmetic.py
    │       │   │   │   ├── test_arrow_interface.py
    │       │   │   │   ├── test_block_internals.py
    │       │   │   │   ├── test_constructors.py
    │       │   │   │   ├── test_cumulative.py
    │       │   │   │   ├── test_iteration.py
    │       │   │   │   ├── test_logical_ops.py
    │       │   │   │   ├── test_nonunique_indexes.py
    │       │   │   │   ├── test_npfuncs.py
    │       │   │   │   ├── test_query_eval.py
    │       │   │   │   ├── test_reductions.py
    │       │   │   │   ├── test_repr.py
    │       │   │   │   ├── test_stack_unstack.py
    │       │   │   │   ├── test_subclass.py
    │       │   │   │   ├── test_ufunc.py
    │       │   │   │   ├── test_unary.py
    │       │   │   │   └── test_validate.py
    │       │   │   ├── generic
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── test_duplicate_labels.py
    │       │   │   │   ├── test_finalize.py
    │       │   │   │   ├── test_frame.py
    │       │   │   │   ├── test_generic.py
    │       │   │   │   ├── test_label_or_level_utils.py
    │       │   │   │   ├── test_series.py
    │       │   │   │   └── test_to_xarray.py
    │       │   │   ├── groupby
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── aggregate
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_aggregate.py
    │       │   │   │   │   ├── test_cython.py
    │       │   │   │   │   ├── test_numba.py
    │       │   │   │   │   └── test_other.py
    │       │   │   │   ├── conftest.py
    │       │   │   │   ├── methods
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_describe.py
    │       │   │   │   │   ├── test_groupby_shift_diff.py
    │       │   │   │   │   ├── test_is_monotonic.py
    │       │   │   │   │   ├── test_kurt.py
    │       │   │   │   │   ├── test_nlargest_nsmallest.py
    │       │   │   │   │   ├── test_nth.py
    │       │   │   │   │   ├── test_quantile.py
    │       │   │   │   │   ├── test_rank.py
    │       │   │   │   │   ├── test_sample.py
    │       │   │   │   │   ├── test_size.py
    │       │   │   │   │   ├── test_skew.py
    │       │   │   │   │   └── test_value_counts.py
    │       │   │   │   ├── test_all_methods.py
    │       │   │   │   ├── test_api.py
    │       │   │   │   ├── test_apply.py
    │       │   │   │   ├── test_bin_groupby.py
    │       │   │   │   ├── test_categorical.py
    │       │   │   │   ├── test_counting.py
    │       │   │   │   ├── test_cumulative.py
    │       │   │   │   ├── test_filters.py
    │       │   │   │   ├── test_groupby.py
    │       │   │   │   ├── test_groupby_dropna.py
    │       │   │   │   ├── test_groupby_subclass.py
    │       │   │   │   ├── test_grouping.py
    │       │   │   │   ├── test_index_as_string.py
    │       │   │   │   ├── test_indexing.py
    │       │   │   │   ├── test_libgroupby.py
    │       │   │   │   ├── test_missing.py
    │       │   │   │   ├── test_numba.py
    │       │   │   │   ├── test_numeric_only.py
    │       │   │   │   ├── test_pipe.py
    │       │   │   │   ├── test_raises.py
    │       │   │   │   ├── test_reductions.py
    │       │   │   │   ├── test_timegrouper.py
    │       │   │   │   └── transform
    │       │   │   │       ├── __init__.py
    │       │   │   │       ├── test_numba.py
    │       │   │   │       └── test_transform.py
    │       │   │   ├── indexes
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── base_class
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_constructors.py
    │       │   │   │   │   ├── test_formats.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_pickle.py
    │       │   │   │   │   ├── test_reshape.py
    │       │   │   │   │   ├── test_setops.py
    │       │   │   │   │   └── test_where.py
    │       │   │   │   ├── categorical
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_append.py
    │       │   │   │   │   ├── test_astype.py
    │       │   │   │   │   ├── test_category.py
    │       │   │   │   │   ├── test_constructors.py
    │       │   │   │   │   ├── test_equals.py
    │       │   │   │   │   ├── test_fillna.py
    │       │   │   │   │   ├── test_formats.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_map.py
    │       │   │   │   │   ├── test_reindex.py
    │       │   │   │   │   └── test_setops.py
    │       │   │   │   ├── conftest.py
    │       │   │   │   ├── datetimelike_
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_drop_duplicates.py
    │       │   │   │   │   ├── test_equals.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_is_monotonic.py
    │       │   │   │   │   ├── test_nat.py
    │       │   │   │   │   ├── test_sort_values.py
    │       │   │   │   │   └── test_value_counts.py
    │       │   │   │   ├── datetimes
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── methods
    │       │   │   │   │   │   ├── __init__.py
    │       │   │   │   │   │   ├── test_asof.py
    │       │   │   │   │   │   ├── test_astype.py
    │       │   │   │   │   │   ├── test_delete.py
    │       │   │   │   │   │   ├── test_factorize.py
    │       │   │   │   │   │   ├── test_fillna.py
    │       │   │   │   │   │   ├── test_insert.py
    │       │   │   │   │   │   ├── test_isocalendar.py
    │       │   │   │   │   │   ├── test_map.py
    │       │   │   │   │   │   ├── test_normalize.py
    │       │   │   │   │   │   ├── test_repeat.py
    │       │   │   │   │   │   ├── test_resolution.py
    │       │   │   │   │   │   ├── test_round.py
    │       │   │   │   │   │   ├── test_shift.py
    │       │   │   │   │   │   ├── test_snap.py
    │       │   │   │   │   │   ├── test_to_frame.py
    │       │   │   │   │   │   ├── test_to_julian_date.py
    │       │   │   │   │   │   ├── test_to_period.py
    │       │   │   │   │   │   ├── test_to_pydatetime.py
    │       │   │   │   │   │   ├── test_to_series.py
    │       │   │   │   │   │   ├── test_tz_convert.py
    │       │   │   │   │   │   ├── test_tz_localize.py
    │       │   │   │   │   │   └── test_unique.py
    │       │   │   │   │   ├── test_arithmetic.py
    │       │   │   │   │   ├── test_constructors.py
    │       │   │   │   │   ├── test_date_range.py
    │       │   │   │   │   ├── test_datetime.py
    │       │   │   │   │   ├── test_formats.py
    │       │   │   │   │   ├── test_freq_attr.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_iter.py
    │       │   │   │   │   ├── test_join.py
    │       │   │   │   │   ├── test_npfuncs.py
    │       │   │   │   │   ├── test_ops.py
    │       │   │   │   │   ├── test_partial_slicing.py
    │       │   │   │   │   ├── test_pickle.py
    │       │   │   │   │   ├── test_reindex.py
    │       │   │   │   │   ├── test_scalar_compat.py
    │       │   │   │   │   ├── test_setops.py
    │       │   │   │   │   └── test_timezones.py
    │       │   │   │   ├── interval
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_astype.py
    │       │   │   │   │   ├── test_constructors.py
    │       │   │   │   │   ├── test_equals.py
    │       │   │   │   │   ├── test_formats.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_interval.py
    │       │   │   │   │   ├── test_interval_range.py
    │       │   │   │   │   ├── test_interval_tree.py
    │       │   │   │   │   ├── test_join.py
    │       │   │   │   │   ├── test_pickle.py
    │       │   │   │   │   └── test_setops.py
    │       │   │   │   ├── multi
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── conftest.py
    │       │   │   │   │   ├── test_analytics.py
    │       │   │   │   │   ├── test_astype.py
    │       │   │   │   │   ├── test_compat.py
    │       │   │   │   │   ├── test_constructors.py
    │       │   │   │   │   ├── test_conversion.py
    │       │   │   │   │   ├── test_copy.py
    │       │   │   │   │   ├── test_drop.py
    │       │   │   │   │   ├── test_duplicates.py
    │       │   │   │   │   ├── test_equivalence.py
    │       │   │   │   │   ├── test_formats.py
    │       │   │   │   │   ├── test_get_level_values.py
    │       │   │   │   │   ├── test_get_set.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_integrity.py
    │       │   │   │   │   ├── test_isin.py
    │       │   │   │   │   ├── test_join.py
    │       │   │   │   │   ├── test_lexsort.py
    │       │   │   │   │   ├── test_missing.py
    │       │   │   │   │   ├── test_monotonic.py
    │       │   │   │   │   ├── test_names.py
    │       │   │   │   │   ├── test_partial_indexing.py
    │       │   │   │   │   ├── test_pickle.py
    │       │   │   │   │   ├── test_reindex.py
    │       │   │   │   │   ├── test_reshape.py
    │       │   │   │   │   ├── test_setops.py
    │       │   │   │   │   ├── test_sorting.py
    │       │   │   │   │   ├── test_take.py
    │       │   │   │   │   └── test_util.py
    │       │   │   │   ├── numeric
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_astype.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_join.py
    │       │   │   │   │   ├── test_numeric.py
    │       │   │   │   │   └── test_setops.py
    │       │   │   │   ├── object
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_astype.py
    │       │   │   │   │   └── test_indexing.py
    │       │   │   │   ├── period
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── methods
    │       │   │   │   │   │   ├── __init__.py
    │       │   │   │   │   │   ├── test_asfreq.py
    │       │   │   │   │   │   ├── test_astype.py
    │       │   │   │   │   │   ├── test_factorize.py
    │       │   │   │   │   │   ├── test_fillna.py
    │       │   │   │   │   │   ├── test_insert.py
    │       │   │   │   │   │   ├── test_is_full.py
    │       │   │   │   │   │   ├── test_repeat.py
    │       │   │   │   │   │   ├── test_shift.py
    │       │   │   │   │   │   └── test_to_timestamp.py
    │       │   │   │   │   ├── test_constructors.py
    │       │   │   │   │   ├── test_formats.py
    │       │   │   │   │   ├── test_freq_attr.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_join.py
    │       │   │   │   │   ├── test_monotonic.py
    │       │   │   │   │   ├── test_partial_slicing.py
    │       │   │   │   │   ├── test_period.py
    │       │   │   │   │   ├── test_period_range.py
    │       │   │   │   │   ├── test_pickle.py
    │       │   │   │   │   ├── test_resolution.py
    │       │   │   │   │   ├── test_scalar_compat.py
    │       │   │   │   │   ├── test_searchsorted.py
    │       │   │   │   │   ├── test_setops.py
    │       │   │   │   │   └── test_tools.py
    │       │   │   │   ├── ranges
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_constructors.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_join.py
    │       │   │   │   │   ├── test_range.py
    │       │   │   │   │   └── test_setops.py
    │       │   │   │   ├── string
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_astype.py
    │       │   │   │   │   └── test_indexing.py
    │       │   │   │   ├── test_any_index.py
    │       │   │   │   ├── test_base.py
    │       │   │   │   ├── test_common.py
    │       │   │   │   ├── test_datetimelike.py
    │       │   │   │   ├── test_engines.py
    │       │   │   │   ├── test_frozen.py
    │       │   │   │   ├── test_index_new.py
    │       │   │   │   ├── test_indexing.py
    │       │   │   │   ├── test_numpy_compat.py
    │       │   │   │   ├── test_old_base.py
    │       │   │   │   ├── test_setops.py
    │       │   │   │   ├── test_subclass.py
    │       │   │   │   └── timedeltas
    │       │   │   │       ├── __init__.py
    │       │   │   │       ├── methods
    │       │   │   │       │   ├── __init__.py
    │       │   │   │       │   ├── test_astype.py
    │       │   │   │       │   ├── test_factorize.py
    │       │   │   │       │   ├── test_fillna.py
    │       │   │   │       │   ├── test_insert.py
    │       │   │   │       │   ├── test_repeat.py
    │       │   │   │       │   └── test_shift.py
    │       │   │   │       ├── test_arithmetic.py
    │       │   │   │       ├── test_constructors.py
    │       │   │   │       ├── test_delete.py
    │       │   │   │       ├── test_formats.py
    │       │   │   │       ├── test_freq_attr.py
    │       │   │   │       ├── test_indexing.py
    │       │   │   │       ├── test_join.py
    │       │   │   │       ├── test_ops.py
    │       │   │   │       ├── test_pickle.py
    │       │   │   │       ├── test_scalar_compat.py
    │       │   │   │       ├── test_searchsorted.py
    │       │   │   │       ├── test_setops.py
    │       │   │   │       ├── test_timedelta.py
    │       │   │   │       └── test_timedelta_range.py
    │       │   │   ├── indexing
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── common.py
    │       │   │   │   ├── interval
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_interval.py
    │       │   │   │   │   └── test_interval_new.py
    │       │   │   │   ├── multiindex
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_chaining_and_caching.py
    │       │   │   │   │   ├── test_datetime.py
    │       │   │   │   │   ├── test_getitem.py
    │       │   │   │   │   ├── test_iloc.py
    │       │   │   │   │   ├── test_indexing_slow.py
    │       │   │   │   │   ├── test_loc.py
    │       │   │   │   │   ├── test_multiindex.py
    │       │   │   │   │   ├── test_partial.py
    │       │   │   │   │   ├── test_setitem.py
    │       │   │   │   │   ├── test_slice.py
    │       │   │   │   │   └── test_sorted.py
    │       │   │   │   ├── test_at.py
    │       │   │   │   ├── test_categorical.py
    │       │   │   │   ├── test_chaining_and_caching.py
    │       │   │   │   ├── test_check_indexer.py
    │       │   │   │   ├── test_coercion.py
    │       │   │   │   ├── test_datetime.py
    │       │   │   │   ├── test_floats.py
    │       │   │   │   ├── test_iat.py
    │       │   │   │   ├── test_iloc.py
    │       │   │   │   ├── test_indexers.py
    │       │   │   │   ├── test_indexing.py
    │       │   │   │   ├── test_loc.py
    │       │   │   │   ├── test_na_indexing.py
    │       │   │   │   ├── test_partial.py
    │       │   │   │   └── test_scalar.py
    │       │   │   ├── interchange
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── test_impl.py
    │       │   │   │   ├── test_spec_conformance.py
    │       │   │   │   └── test_utils.py
    │       │   │   ├── internals
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── test_api.py
    │       │   │   │   └── test_internals.py
    │       │   │   ├── io
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── conftest.py
    │       │   │   │   ├── excel
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_odf.py
    │       │   │   │   │   ├── test_odswriter.py
    │       │   │   │   │   ├── test_openpyxl.py
    │       │   │   │   │   ├── test_readers.py
    │       │   │   │   │   ├── test_style.py
    │       │   │   │   │   ├── test_writers.py
    │       │   │   │   │   ├── test_xlrd.py
    │       │   │   │   │   └── test_xlsxwriter.py
    │       │   │   │   ├── formats
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── style
    │       │   │   │   │   │   ├── __init__.py
    │       │   │   │   │   │   ├── test_bar.py
    │       │   │   │   │   │   ├── test_exceptions.py
    │       │   │   │   │   │   ├── test_format.py
    │       │   │   │   │   │   ├── test_highlight.py
    │       │   │   │   │   │   ├── test_html.py
    │       │   │   │   │   │   ├── test_matplotlib.py
    │       │   │   │   │   │   ├── test_non_unique.py
    │       │   │   │   │   │   ├── test_style.py
    │       │   │   │   │   │   ├── test_to_latex.py
    │       │   │   │   │   │   ├── test_to_string.py
    │       │   │   │   │   │   ├── test_to_typst.py
    │       │   │   │   │   │   └── test_tooltip.py
    │       │   │   │   │   ├── test_console.py
    │       │   │   │   │   ├── test_css.py
    │       │   │   │   │   ├── test_eng_formatting.py
    │       │   │   │   │   ├── test_format.py
    │       │   │   │   │   ├── test_ipython_compat.py
    │       │   │   │   │   ├── test_printing.py
    │       │   │   │   │   ├── test_to_csv.py
    │       │   │   │   │   ├── test_to_excel.py
    │       │   │   │   │   ├── test_to_html.py
    │       │   │   │   │   ├── test_to_latex.py
    │       │   │   │   │   ├── test_to_markdown.py
    │       │   │   │   │   └── test_to_string.py
    │       │   │   │   ├── generate_legacy_storage_files.py
    │       │   │   │   ├── json
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── conftest.py
    │       │   │   │   │   ├── test_compression.py
    │       │   │   │   │   ├── test_deprecated_kwargs.py
    │       │   │   │   │   ├── test_json_table_schema.py
    │       │   │   │   │   ├── test_json_table_schema_ext_dtype.py
    │       │   │   │   │   ├── test_normalize.py
    │       │   │   │   │   ├── test_pandas.py
    │       │   │   │   │   ├── test_readlines.py
    │       │   │   │   │   └── test_ujson.py
    │       │   │   │   ├── parser
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── common
    │       │   │   │   │   │   ├── __init__.py
    │       │   │   │   │   │   ├── test_chunksize.py
    │       │   │   │   │   │   ├── test_common_basic.py
    │       │   │   │   │   │   ├── test_data_list.py
    │       │   │   │   │   │   ├── test_decimal.py
    │       │   │   │   │   │   ├── test_file_buffer_url.py
    │       │   │   │   │   │   ├── test_float.py
    │       │   │   │   │   │   ├── test_index.py
    │       │   │   │   │   │   ├── test_inf.py
    │       │   │   │   │   │   ├── test_ints.py
    │       │   │   │   │   │   ├── test_iterator.py
    │       │   │   │   │   │   └── test_read_errors.py
    │       │   │   │   │   ├── conftest.py
    │       │   │   │   │   ├── dtypes
    │       │   │   │   │   │   ├── __init__.py
    │       │   │   │   │   │   ├── test_categorical.py
    │       │   │   │   │   │   ├── test_dtypes_basic.py
    │       │   │   │   │   │   └── test_empty.py
    │       │   │   │   │   ├── test_c_parser_only.py
    │       │   │   │   │   ├── test_comment.py
    │       │   │   │   │   ├── test_compression.py
    │       │   │   │   │   ├── test_concatenate_chunks.py
    │       │   │   │   │   ├── test_converters.py
    │       │   │   │   │   ├── test_dialect.py
    │       │   │   │   │   ├── test_encoding.py
    │       │   │   │   │   ├── test_header.py
    │       │   │   │   │   ├── test_index_col.py
    │       │   │   │   │   ├── test_mangle_dupes.py
    │       │   │   │   │   ├── test_multi_thread.py
    │       │   │   │   │   ├── test_na_values.py
    │       │   │   │   │   ├── test_network.py
    │       │   │   │   │   ├── test_parse_dates.py
    │       │   │   │   │   ├── test_python_parser_only.py
    │       │   │   │   │   ├── test_quoting.py
    │       │   │   │   │   ├── test_read_fwf.py
    │       │   │   │   │   ├── test_skiprows.py
    │       │   │   │   │   ├── test_textreader.py
    │       │   │   │   │   ├── test_unsupported.py
    │       │   │   │   │   ├── test_upcast.py
    │       │   │   │   │   └── usecols
    │       │   │   │   │       ├── __init__.py
    │       │   │   │   │       ├── test_parse_dates.py
    │       │   │   │   │       ├── test_strings.py
    │       │   │   │   │       └── test_usecols_basic.py
    │       │   │   │   ├── pytables
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── common.py
    │       │   │   │   │   ├── conftest.py
    │       │   │   │   │   ├── test_append.py
    │       │   │   │   │   ├── test_categorical.py
    │       │   │   │   │   ├── test_compat.py
    │       │   │   │   │   ├── test_complex.py
    │       │   │   │   │   ├── test_errors.py
    │       │   │   │   │   ├── test_file_handling.py
    │       │   │   │   │   ├── test_keys.py
    │       │   │   │   │   ├── test_put.py
    │       │   │   │   │   ├── test_pytables_missing.py
    │       │   │   │   │   ├── test_read.py
    │       │   │   │   │   ├── test_retain_attributes.py
    │       │   │   │   │   ├── test_round_trip.py
    │       │   │   │   │   ├── test_select.py
    │       │   │   │   │   ├── test_store.py
    │       │   │   │   │   ├── test_subclass.py
    │       │   │   │   │   ├── test_time_series.py
    │       │   │   │   │   └── test_timezones.py
    │       │   │   │   ├── sas
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_byteswap.py
    │       │   │   │   │   ├── test_sas.py
    │       │   │   │   │   ├── test_sas7bdat.py
    │       │   │   │   │   └── test_xport.py
    │       │   │   │   ├── test_clipboard.py
    │       │   │   │   ├── test_common.py
    │       │   │   │   ├── test_compression.py
    │       │   │   │   ├── test_feather.py
    │       │   │   │   ├── test_fsspec.py
    │       │   │   │   ├── test_gcs.py
    │       │   │   │   ├── test_html.py
    │       │   │   │   ├── test_http_headers.py
    │       │   │   │   ├── test_iceberg.py
    │       │   │   │   ├── test_orc.py
    │       │   │   │   ├── test_parquet.py
    │       │   │   │   ├── test_pickle.py
    │       │   │   │   ├── test_s3.py
    │       │   │   │   ├── test_spss.py
    │       │   │   │   ├── test_sql.py
    │       │   │   │   ├── test_stata.py
    │       │   │   │   └── xml
    │       │   │   │       ├── __init__.py
    │       │   │   │       ├── conftest.py
    │       │   │   │       ├── test_to_xml.py
    │       │   │   │       ├── test_xml.py
    │       │   │   │       └── test_xml_dtypes.py
    │       │   │   ├── libs
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── test_hashtable.py
    │       │   │   │   ├── test_join.py
    │       │   │   │   ├── test_lib.py
    │       │   │   │   └── test_libalgos.py
    │       │   │   ├── plotting
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── common.py
    │       │   │   │   ├── conftest.py
    │       │   │   │   ├── frame
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_frame.py
    │       │   │   │   │   ├── test_frame_color.py
    │       │   │   │   │   ├── test_frame_groupby.py
    │       │   │   │   │   ├── test_frame_legend.py
    │       │   │   │   │   ├── test_frame_subplots.py
    │       │   │   │   │   └── test_hist_box_by.py
    │       │   │   │   ├── test_backend.py
    │       │   │   │   ├── test_boxplot_method.py
    │       │   │   │   ├── test_common.py
    │       │   │   │   ├── test_converter.py
    │       │   │   │   ├── test_datetimelike.py
    │       │   │   │   ├── test_groupby.py
    │       │   │   │   ├── test_hist_method.py
    │       │   │   │   ├── test_misc.py
    │       │   │   │   ├── test_series.py
    │       │   │   │   └── test_style.py
    │       │   │   ├── reductions
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── test_reductions.py
    │       │   │   │   └── test_stat_reductions.py
    │       │   │   ├── resample
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── conftest.py
    │       │   │   │   ├── test_base.py
    │       │   │   │   ├── test_datetime_index.py
    │       │   │   │   ├── test_period_index.py
    │       │   │   │   ├── test_resample_api.py
    │       │   │   │   ├── test_resampler_grouper.py
    │       │   │   │   ├── test_time_grouper.py
    │       │   │   │   └── test_timedelta.py
    │       │   │   ├── reshape
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── concat
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_append.py
    │       │   │   │   │   ├── test_append_common.py
    │       │   │   │   │   ├── test_categorical.py
    │       │   │   │   │   ├── test_concat.py
    │       │   │   │   │   ├── test_dataframe.py
    │       │   │   │   │   ├── test_datetimes.py
    │       │   │   │   │   ├── test_empty.py
    │       │   │   │   │   ├── test_index.py
    │       │   │   │   │   ├── test_invalid.py
    │       │   │   │   │   ├── test_series.py
    │       │   │   │   │   └── test_sort.py
    │       │   │   │   ├── merge
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_join.py
    │       │   │   │   │   ├── test_merge.py
    │       │   │   │   │   ├── test_merge_antijoin.py
    │       │   │   │   │   ├── test_merge_asof.py
    │       │   │   │   │   ├── test_merge_cross.py
    │       │   │   │   │   ├── test_merge_index_as_string.py
    │       │   │   │   │   ├── test_merge_ordered.py
    │       │   │   │   │   └── test_multi.py
    │       │   │   │   ├── test_crosstab.py
    │       │   │   │   ├── test_cut.py
    │       │   │   │   ├── test_from_dummies.py
    │       │   │   │   ├── test_get_dummies.py
    │       │   │   │   ├── test_melt.py
    │       │   │   │   ├── test_pivot.py
    │       │   │   │   ├── test_pivot_multilevel.py
    │       │   │   │   ├── test_qcut.py
    │       │   │   │   └── test_union_categoricals.py
    │       │   │   ├── scalar
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── interval
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_arithmetic.py
    │       │   │   │   │   ├── test_constructors.py
    │       │   │   │   │   ├── test_contains.py
    │       │   │   │   │   ├── test_formats.py
    │       │   │   │   │   ├── test_interval.py
    │       │   │   │   │   └── test_overlaps.py
    │       │   │   │   ├── period
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_arithmetic.py
    │       │   │   │   │   ├── test_asfreq.py
    │       │   │   │   │   └── test_period.py
    │       │   │   │   ├── test_na_scalar.py
    │       │   │   │   ├── test_nat.py
    │       │   │   │   ├── timedelta
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── methods
    │       │   │   │   │   │   ├── __init__.py
    │       │   │   │   │   │   ├── test_as_unit.py
    │       │   │   │   │   │   └── test_round.py
    │       │   │   │   │   ├── test_arithmetic.py
    │       │   │   │   │   ├── test_constructors.py
    │       │   │   │   │   ├── test_formats.py
    │       │   │   │   │   └── test_timedelta.py
    │       │   │   │   └── timestamp
    │       │   │   │       ├── __init__.py
    │       │   │   │       ├── methods
    │       │   │   │       │   ├── __init__.py
    │       │   │   │       │   ├── test_as_unit.py
    │       │   │   │       │   ├── test_normalize.py
    │       │   │   │       │   ├── test_replace.py
    │       │   │   │       │   ├── test_round.py
    │       │   │   │       │   ├── test_timestamp_method.py
    │       │   │   │       │   ├── test_to_julian_date.py
    │       │   │   │       │   ├── test_to_pydatetime.py
    │       │   │   │       │   ├── test_tz_convert.py
    │       │   │   │       │   └── test_tz_localize.py
    │       │   │   │       ├── test_arithmetic.py
    │       │   │   │       ├── test_comparisons.py
    │       │   │   │       ├── test_constructors.py
    │       │   │   │       ├── test_formats.py
    │       │   │   │       ├── test_timestamp.py
    │       │   │   │       └── test_timezones.py
    │       │   │   ├── series
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── accessors
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_cat_accessor.py
    │       │   │   │   │   ├── test_dt_accessor.py
    │       │   │   │   │   ├── test_list_accessor.py
    │       │   │   │   │   ├── test_sparse_accessor.py
    │       │   │   │   │   ├── test_str_accessor.py
    │       │   │   │   │   └── test_struct_accessor.py
    │       │   │   │   ├── indexing
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_datetime.py
    │       │   │   │   │   ├── test_delitem.py
    │       │   │   │   │   ├── test_get.py
    │       │   │   │   │   ├── test_getitem.py
    │       │   │   │   │   ├── test_indexing.py
    │       │   │   │   │   ├── test_mask.py
    │       │   │   │   │   ├── test_set_value.py
    │       │   │   │   │   ├── test_setitem.py
    │       │   │   │   │   ├── test_take.py
    │       │   │   │   │   ├── test_where.py
    │       │   │   │   │   └── test_xs.py
    │       │   │   │   ├── methods
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_add_prefix_suffix.py
    │       │   │   │   │   ├── test_align.py
    │       │   │   │   │   ├── test_argsort.py
    │       │   │   │   │   ├── test_asof.py
    │       │   │   │   │   ├── test_astype.py
    │       │   │   │   │   ├── test_autocorr.py
    │       │   │   │   │   ├── test_between.py
    │       │   │   │   │   ├── test_case_when.py
    │       │   │   │   │   ├── test_clip.py
    │       │   │   │   │   ├── test_combine.py
    │       │   │   │   │   ├── test_combine_first.py
    │       │   │   │   │   ├── test_compare.py
    │       │   │   │   │   ├── test_convert_dtypes.py
    │       │   │   │   │   ├── test_copy.py
    │       │   │   │   │   ├── test_count.py
    │       │   │   │   │   ├── test_cov_corr.py
    │       │   │   │   │   ├── test_describe.py
    │       │   │   │   │   ├── test_diff.py
    │       │   │   │   │   ├── test_drop.py
    │       │   │   │   │   ├── test_drop_duplicates.py
    │       │   │   │   │   ├── test_dropna.py
    │       │   │   │   │   ├── test_dtypes.py
    │       │   │   │   │   ├── test_duplicated.py
    │       │   │   │   │   ├── test_equals.py
    │       │   │   │   │   ├── test_explode.py
    │       │   │   │   │   ├── test_fillna.py
    │       │   │   │   │   ├── test_get_numeric_data.py
    │       │   │   │   │   ├── test_head_tail.py
    │       │   │   │   │   ├── test_infer_objects.py
    │       │   │   │   │   ├── test_info.py
    │       │   │   │   │   ├── test_interpolate.py
    │       │   │   │   │   ├── test_is_monotonic.py
    │       │   │   │   │   ├── test_is_unique.py
    │       │   │   │   │   ├── test_isin.py
    │       │   │   │   │   ├── test_isna.py
    │       │   │   │   │   ├── test_item.py
    │       │   │   │   │   ├── test_map.py
    │       │   │   │   │   ├── test_matmul.py
    │       │   │   │   │   ├── test_nlargest.py
    │       │   │   │   │   ├── test_nunique.py
    │       │   │   │   │   ├── test_pct_change.py
    │       │   │   │   │   ├── test_pop.py
    │       │   │   │   │   ├── test_quantile.py
    │       │   │   │   │   ├── test_rank.py
    │       │   │   │   │   ├── test_reindex.py
    │       │   │   │   │   ├── test_reindex_like.py
    │       │   │   │   │   ├── test_rename.py
    │       │   │   │   │   ├── test_rename_axis.py
    │       │   │   │   │   ├── test_repeat.py
    │       │   │   │   │   ├── test_replace.py
    │       │   │   │   │   ├── test_reset_index.py
    │       │   │   │   │   ├── test_round.py
    │       │   │   │   │   ├── test_searchsorted.py
    │       │   │   │   │   ├── test_set_name.py
    │       │   │   │   │   ├── test_size.py
    │       │   │   │   │   ├── test_sort_index.py
    │       │   │   │   │   ├── test_sort_values.py
    │       │   │   │   │   ├── test_to_csv.py
    │       │   │   │   │   ├── test_to_dict.py
    │       │   │   │   │   ├── test_to_frame.py
    │       │   │   │   │   ├── test_to_numpy.py
    │       │   │   │   │   ├── test_tolist.py
    │       │   │   │   │   ├── test_truncate.py
    │       │   │   │   │   ├── test_tz_localize.py
    │       │   │   │   │   ├── test_unique.py
    │       │   │   │   │   ├── test_unstack.py
    │       │   │   │   │   ├── test_update.py
    │       │   │   │   │   ├── test_value_counts.py
    │       │   │   │   │   └── test_values.py
    │       │   │   │   ├── test_api.py
    │       │   │   │   ├── test_arithmetic.py
    │       │   │   │   ├── test_arrow_interface.py
    │       │   │   │   ├── test_constructors.py
    │       │   │   │   ├── test_cumulative.py
    │       │   │   │   ├── test_formats.py
    │       │   │   │   ├── test_iteration.py
    │       │   │   │   ├── test_logical_ops.py
    │       │   │   │   ├── test_missing.py
    │       │   │   │   ├── test_npfuncs.py
    │       │   │   │   ├── test_reductions.py
    │       │   │   │   ├── test_subclass.py
    │       │   │   │   ├── test_ufunc.py
    │       │   │   │   ├── test_unary.py
    │       │   │   │   └── test_validate.py
    │       │   │   ├── strings
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── conftest.py
    │       │   │   │   ├── test_api.py
    │       │   │   │   ├── test_case_justify.py
    │       │   │   │   ├── test_cat.py
    │       │   │   │   ├── test_extract.py
    │       │   │   │   ├── test_find_replace.py
    │       │   │   │   ├── test_get_dummies.py
    │       │   │   │   ├── test_split_partition.py
    │       │   │   │   ├── test_string_array.py
    │       │   │   │   └── test_strings.py
    │       │   │   ├── test_aggregation.py
    │       │   │   ├── test_algos.py
    │       │   │   ├── test_col.py
    │       │   │   ├── test_common.py
    │       │   │   ├── test_downstream.py
    │       │   │   ├── test_errors.py
    │       │   │   ├── test_expressions.py
    │       │   │   ├── test_flags.py
    │       │   │   ├── test_multilevel.py
    │       │   │   ├── test_nanops.py
    │       │   │   ├── test_optional_dependency.py
    │       │   │   ├── test_register_accessor.py
    │       │   │   ├── test_sorting.py
    │       │   │   ├── test_take.py
    │       │   │   ├── tools
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── test_to_datetime.py
    │       │   │   │   ├── test_to_numeric.py
    │       │   │   │   ├── test_to_time.py
    │       │   │   │   └── test_to_timedelta.py
    │       │   │   ├── tseries
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── frequencies
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_freq_code.py
    │       │   │   │   │   ├── test_frequencies.py
    │       │   │   │   │   └── test_inference.py
    │       │   │   │   ├── holiday
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── test_calendar.py
    │       │   │   │   │   ├── test_federal.py
    │       │   │   │   │   ├── test_holiday.py
    │       │   │   │   │   └── test_observance.py
    │       │   │   │   └── offsets
    │       │   │   │       ├── __init__.py
    │       │   │   │       ├── common.py
    │       │   │   │       ├── test_business_day.py
    │       │   │   │       ├── test_business_halfyear.py
    │       │   │   │       ├── test_business_hour.py
    │       │   │   │       ├── test_business_month.py
    │       │   │   │       ├── test_business_quarter.py
    │       │   │   │       ├── test_business_year.py
    │       │   │   │       ├── test_common.py
    │       │   │   │       ├── test_custom_business_day.py
    │       │   │   │       ├── test_custom_business_hour.py
    │       │   │   │       ├── test_custom_business_month.py
    │       │   │   │       ├── test_dst.py
    │       │   │   │       ├── test_easter.py
    │       │   │   │       ├── test_fiscal.py
    │       │   │   │       ├── test_halfyear.py
    │       │   │   │       ├── test_index.py
    │       │   │   │       ├── test_month.py
    │       │   │   │       ├── test_offsets.py
    │       │   │   │       ├── test_offsets_properties.py
    │       │   │   │       ├── test_quarter.py
    │       │   │   │       ├── test_ticks.py
    │       │   │   │       ├── test_week.py
    │       │   │   │       └── test_year.py
    │       │   │   ├── tslibs
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── test_api.py
    │       │   │   │   ├── test_array_to_datetime.py
    │       │   │   │   ├── test_ccalendar.py
    │       │   │   │   ├── test_conversion.py
    │       │   │   │   ├── test_fields.py
    │       │   │   │   ├── test_libfrequencies.py
    │       │   │   │   ├── test_liboffsets.py
    │       │   │   │   ├── test_np_datetime.py
    │       │   │   │   ├── test_npy_units.py
    │       │   │   │   ├── test_parse_iso8601.py
    │       │   │   │   ├── test_parsing.py
    │       │   │   │   ├── test_period.py
    │       │   │   │   ├── test_resolution.py
    │       │   │   │   ├── test_strptime.py
    │       │   │   │   ├── test_timedeltas.py
    │       │   │   │   ├── test_timezones.py
    │       │   │   │   ├── test_to_offset.py
    │       │   │   │   └── test_tzconversion.py
    │       │   │   ├── util
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── conftest.py
    │       │   │   │   ├── test_assert_almost_equal.py
    │       │   │   │   ├── test_assert_attr_equal.py
    │       │   │   │   ├── test_assert_categorical_equal.py
    │       │   │   │   ├── test_assert_extension_array_equal.py
    │       │   │   │   ├── test_assert_frame_equal.py
    │       │   │   │   ├── test_assert_index_equal.py
    │       │   │   │   ├── test_assert_interval_array_equal.py
    │       │   │   │   ├── test_assert_numpy_array_equal.py
    │       │   │   │   ├── test_assert_produces_warning.py
    │       │   │   │   ├── test_assert_series_equal.py
    │       │   │   │   ├── test_deprecate.py
    │       │   │   │   ├── test_deprecate_kwarg.py
    │       │   │   │   ├── test_deprecate_nonkeyword_arguments.py
    │       │   │   │   ├── test_doc.py
    │       │   │   │   ├── test_hashing.py
    │       │   │   │   ├── test_numba.py
    │       │   │   │   ├── test_rewrite_warning.py
    │       │   │   │   ├── test_shares_memory.py
    │       │   │   │   ├── test_show_versions.py
    │       │   │   │   ├── test_util.py
    │       │   │   │   ├── test_validate_args.py
    │       │   │   │   ├── test_validate_args_and_kwargs.py
    │       │   │   │   ├── test_validate_inclusive.py
    │       │   │   │   └── test_validate_kwargs.py
    │       │   │   └── window
    │       │   │       ├── __init__.py
    │       │   │       ├── conftest.py
    │       │   │       ├── moments
    │       │   │       │   ├── __init__.py
    │       │   │       │   ├── conftest.py
    │       │   │       │   ├── test_moments_consistency_ewm.py
    │       │   │       │   ├── test_moments_consistency_expanding.py
    │       │   │       │   └── test_moments_consistency_rolling.py
    │       │   │       ├── test_api.py
    │       │   │       ├── test_apply.py
    │       │   │       ├── test_base_indexer.py
    │       │   │       ├── test_cython_aggregations.py
    │       │   │       ├── test_dtypes.py
    │       │   │       ├── test_ewm.py
    │       │   │       ├── test_expanding.py
    │       │   │       ├── test_groupby.py
    │       │   │       ├── test_numba.py
    │       │   │       ├── test_online.py
    │       │   │       ├── test_pairwise.py
    │       │   │       ├── test_rolling.py
    │       │   │       ├── test_rolling_functions.py
    │       │   │       ├── test_rolling_quantile.py
    │       │   │       ├── test_rolling_skew_kurt.py
    │       │   │       ├── test_timeseries_window.py
    │       │   │       └── test_win_type.py
    │       │   ├── tseries
    │       │   │   ├── __init__.py
    │       │   │   ├── api.py
    │       │   │   ├── frequencies.py
    │       │   │   ├── holiday.py
    │       │   │   └── offsets.py
    │       │   └── util
    │       │       ├── __init__.py
    │       │       ├── _decorators.py
    │       │       ├── _doctools.py
    │       │       ├── _exceptions.py
    │       │       ├── _print_versions.py
    │       │       ├── _test_decorators.py
    │       │       ├── _tester.py
    │       │       ├── _validators.py
    │       │       └── version
    │       │           └── __init__.py
    │       ├── pandas-3.0.1.dist-info
    │       │   ├── DELVEWHEEL
    │       │   ├── INSTALLER
    │       │   ├── LICENSE
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   ├── WHEEL
    │       │   └── entry_points.txt
    │       ├── pandas.libs
    │       │   └── msvcp140-a4c2229bdc2a2a630acdc095b4d86008.dll
    │       ├── pillow-12.1.1.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   ├── licenses
    │       │   │   └── LICENSE
    │       │   ├── top_level.txt
    │       │   └── zip-safe
    │       ├── pip
    │       │   ├── __init__.py
    │       │   ├── __main__.py
    │       │   ├── __pip-runner__.py
    │       │   ├── _internal
    │       │   │   ├── __init__.py
    │       │   │   ├── build_env.py
    │       │   │   ├── cache.py
    │       │   │   ├── cli
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── autocompletion.py
    │       │   │   │   ├── base_command.py
    │       │   │   │   ├── cmdoptions.py
    │       │   │   │   ├── command_context.py
    │       │   │   │   ├── index_command.py
    │       │   │   │   ├── main.py
    │       │   │   │   ├── main_parser.py
    │       │   │   │   ├── parser.py
    │       │   │   │   ├── progress_bars.py
    │       │   │   │   ├── req_command.py
    │       │   │   │   ├── spinners.py
    │       │   │   │   └── status_codes.py
    │       │   │   ├── commands
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── cache.py
    │       │   │   │   ├── check.py
    │       │   │   │   ├── completion.py
    │       │   │   │   ├── configuration.py
    │       │   │   │   ├── debug.py
    │       │   │   │   ├── download.py
    │       │   │   │   ├── freeze.py
    │       │   │   │   ├── hash.py
    │       │   │   │   ├── help.py
    │       │   │   │   ├── index.py
    │       │   │   │   ├── inspect.py
    │       │   │   │   ├── install.py
    │       │   │   │   ├── list.py
    │       │   │   │   ├── lock.py
    │       │   │   │   ├── search.py
    │       │   │   │   ├── show.py
    │       │   │   │   ├── uninstall.py
    │       │   │   │   └── wheel.py
    │       │   │   ├── configuration.py
    │       │   │   ├── distributions
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── installed.py
    │       │   │   │   ├── sdist.py
    │       │   │   │   └── wheel.py
    │       │   │   ├── exceptions.py
    │       │   │   ├── index
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── collector.py
    │       │   │   │   ├── package_finder.py
    │       │   │   │   └── sources.py
    │       │   │   ├── locations
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _distutils.py
    │       │   │   │   ├── _sysconfig.py
    │       │   │   │   └── base.py
    │       │   │   ├── main.py
    │       │   │   ├── metadata
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _json.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── importlib
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── _compat.py
    │       │   │   │   │   ├── _dists.py
    │       │   │   │   │   └── _envs.py
    │       │   │   │   └── pkg_resources.py
    │       │   │   ├── models
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── candidate.py
    │       │   │   │   ├── direct_url.py
    │       │   │   │   ├── format_control.py
    │       │   │   │   ├── index.py
    │       │   │   │   ├── installation_report.py
    │       │   │   │   ├── link.py
    │       │   │   │   ├── release_control.py
    │       │   │   │   ├── scheme.py
    │       │   │   │   ├── search_scope.py
    │       │   │   │   ├── selection_prefs.py
    │       │   │   │   ├── target_python.py
    │       │   │   │   └── wheel.py
    │       │   │   ├── network
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── auth.py
    │       │   │   │   ├── cache.py
    │       │   │   │   ├── download.py
    │       │   │   │   ├── lazy_wheel.py
    │       │   │   │   ├── session.py
    │       │   │   │   ├── utils.py
    │       │   │   │   └── xmlrpc.py
    │       │   │   ├── operations
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── build
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── build_tracker.py
    │       │   │   │   │   ├── metadata.py
    │       │   │   │   │   ├── metadata_editable.py
    │       │   │   │   │   ├── wheel.py
    │       │   │   │   │   └── wheel_editable.py
    │       │   │   │   ├── check.py
    │       │   │   │   ├── freeze.py
    │       │   │   │   ├── install
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   └── wheel.py
    │       │   │   │   └── prepare.py
    │       │   │   ├── pyproject.py
    │       │   │   ├── req
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── constructors.py
    │       │   │   │   ├── pep723.py
    │       │   │   │   ├── req_dependency_group.py
    │       │   │   │   ├── req_file.py
    │       │   │   │   ├── req_install.py
    │       │   │   │   ├── req_set.py
    │       │   │   │   └── req_uninstall.py
    │       │   │   ├── resolution
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── legacy
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   └── resolver.py
    │       │   │   │   └── resolvelib
    │       │   │   │       ├── __init__.py
    │       │   │   │       ├── base.py
    │       │   │   │       ├── candidates.py
    │       │   │   │       ├── factory.py
    │       │   │   │       ├── found_candidates.py
    │       │   │   │       ├── provider.py
    │       │   │   │       ├── reporter.py
    │       │   │   │       ├── requirements.py
    │       │   │   │       └── resolver.py
    │       │   │   ├── self_outdated_check.py
    │       │   │   ├── utils
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _jaraco_text.py
    │       │   │   │   ├── _log.py
    │       │   │   │   ├── appdirs.py
    │       │   │   │   ├── compat.py
    │       │   │   │   ├── compatibility_tags.py
    │       │   │   │   ├── datetime.py
    │       │   │   │   ├── deprecation.py
    │       │   │   │   ├── direct_url_helpers.py
    │       │   │   │   ├── egg_link.py
    │       │   │   │   ├── entrypoints.py
    │       │   │   │   ├── filesystem.py
    │       │   │   │   ├── filetypes.py
    │       │   │   │   ├── glibc.py
    │       │   │   │   ├── hashes.py
    │       │   │   │   ├── logging.py
    │       │   │   │   ├── misc.py
    │       │   │   │   ├── packaging.py
    │       │   │   │   ├── pylock.py
    │       │   │   │   ├── retry.py
    │       │   │   │   ├── subprocess.py
    │       │   │   │   ├── temp_dir.py
    │       │   │   │   ├── unpacking.py
    │       │   │   │   ├── urls.py
    │       │   │   │   ├── virtualenv.py
    │       │   │   │   └── wheel.py
    │       │   │   ├── vcs
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── bazaar.py
    │       │   │   │   ├── git.py
    │       │   │   │   ├── mercurial.py
    │       │   │   │   ├── subversion.py
    │       │   │   │   └── versioncontrol.py
    │       │   │   └── wheel_builder.py
    │       │   ├── _vendor
    │       │   │   ├── README.rst
    │       │   │   ├── __init__.py
    │       │   │   ├── cachecontrol
    │       │   │   │   ├── LICENSE.txt
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _cmd.py
    │       │   │   │   ├── adapter.py
    │       │   │   │   ├── cache.py
    │       │   │   │   ├── caches
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── file_cache.py
    │       │   │   │   │   └── redis_cache.py
    │       │   │   │   ├── controller.py
    │       │   │   │   ├── filewrapper.py
    │       │   │   │   ├── heuristics.py
    │       │   │   │   ├── py.typed
    │       │   │   │   ├── serialize.py
    │       │   │   │   └── wrapper.py
    │       │   │   ├── certifi
    │       │   │   │   ├── LICENSE
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── __main__.py
    │       │   │   │   ├── cacert.pem
    │       │   │   │   ├── core.py
    │       │   │   │   └── py.typed
    │       │   │   ├── dependency_groups
    │       │   │   │   ├── LICENSE.txt
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── __main__.py
    │       │   │   │   ├── _implementation.py
    │       │   │   │   ├── _lint_dependency_groups.py
    │       │   │   │   ├── _pip_wrapper.py
    │       │   │   │   ├── _toml_compat.py
    │       │   │   │   └── py.typed
    │       │   │   ├── distlib
    │       │   │   │   ├── LICENSE.txt
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── compat.py
    │       │   │   │   ├── resources.py
    │       │   │   │   ├── scripts.py
    │       │   │   │   ├── t32.exe
    │       │   │   │   ├── t64-arm.exe
    │       │   │   │   ├── t64.exe
    │       │   │   │   ├── util.py
    │       │   │   │   ├── w32.exe
    │       │   │   │   ├── w64-arm.exe
    │       │   │   │   └── w64.exe
    │       │   │   ├── distro
    │       │   │   │   ├── LICENSE
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── __main__.py
    │       │   │   │   ├── distro.py
    │       │   │   │   └── py.typed
    │       │   │   ├── idna
    │       │   │   │   ├── LICENSE.md
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── codec.py
    │       │   │   │   ├── compat.py
    │       │   │   │   ├── core.py
    │       │   │   │   ├── idnadata.py
    │       │   │   │   ├── intranges.py
    │       │   │   │   ├── package_data.py
    │       │   │   │   ├── py.typed
    │       │   │   │   └── uts46data.py
    │       │   │   ├── msgpack
    │       │   │   │   ├── COPYING
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── exceptions.py
    │       │   │   │   ├── ext.py
    │       │   │   │   └── fallback.py
    │       │   │   ├── packaging
    │       │   │   │   ├── LICENSE
    │       │   │   │   ├── LICENSE.APACHE
    │       │   │   │   ├── LICENSE.BSD
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _elffile.py
    │       │   │   │   ├── _manylinux.py
    │       │   │   │   ├── _musllinux.py
    │       │   │   │   ├── _parser.py
    │       │   │   │   ├── _structures.py
    │       │   │   │   ├── _tokenizer.py
    │       │   │   │   ├── licenses
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   └── _spdx.py
    │       │   │   │   ├── markers.py
    │       │   │   │   ├── metadata.py
    │       │   │   │   ├── py.typed
    │       │   │   │   ├── pylock.py
    │       │   │   │   ├── requirements.py
    │       │   │   │   ├── specifiers.py
    │       │   │   │   ├── tags.py
    │       │   │   │   ├── utils.py
    │       │   │   │   └── version.py
    │       │   │   ├── pkg_resources
    │       │   │   │   ├── LICENSE
    │       │   │   │   └── __init__.py
    │       │   │   ├── platformdirs
    │       │   │   │   ├── LICENSE
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── __main__.py
    │       │   │   │   ├── android.py
    │       │   │   │   ├── api.py
    │       │   │   │   ├── macos.py
    │       │   │   │   ├── py.typed
    │       │   │   │   ├── unix.py
    │       │   │   │   ├── version.py
    │       │   │   │   └── windows.py
    │       │   │   ├── pygments
    │       │   │   │   ├── LICENSE
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── __main__.py
    │       │   │   │   ├── console.py
    │       │   │   │   ├── filter.py
    │       │   │   │   ├── filters
    │       │   │   │   │   └── __init__.py
    │       │   │   │   ├── formatter.py
    │       │   │   │   ├── formatters
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   └── _mapping.py
    │       │   │   │   ├── lexer.py
    │       │   │   │   ├── lexers
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── _mapping.py
    │       │   │   │   │   └── python.py
    │       │   │   │   ├── modeline.py
    │       │   │   │   ├── plugin.py
    │       │   │   │   ├── regexopt.py
    │       │   │   │   ├── scanner.py
    │       │   │   │   ├── sphinxext.py
    │       │   │   │   ├── style.py
    │       │   │   │   ├── styles
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   └── _mapping.py
    │       │   │   │   ├── token.py
    │       │   │   │   ├── unistring.py
    │       │   │   │   └── util.py
    │       │   │   ├── pyproject_hooks
    │       │   │   │   ├── LICENSE
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _impl.py
    │       │   │   │   ├── _in_process
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   └── _in_process.py
    │       │   │   │   └── py.typed
    │       │   │   ├── requests
    │       │   │   │   ├── LICENSE
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── __version__.py
    │       │   │   │   ├── _internal_utils.py
    │       │   │   │   ├── adapters.py
    │       │   │   │   ├── api.py
    │       │   │   │   ├── auth.py
    │       │   │   │   ├── certs.py
    │       │   │   │   ├── compat.py
    │       │   │   │   ├── cookies.py
    │       │   │   │   ├── exceptions.py
    │       │   │   │   ├── help.py
    │       │   │   │   ├── hooks.py
    │       │   │   │   ├── models.py
    │       │   │   │   ├── packages.py
    │       │   │   │   ├── sessions.py
    │       │   │   │   ├── status_codes.py
    │       │   │   │   ├── structures.py
    │       │   │   │   └── utils.py
    │       │   │   ├── resolvelib
    │       │   │   │   ├── LICENSE
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── providers.py
    │       │   │   │   ├── py.typed
    │       │   │   │   ├── reporters.py
    │       │   │   │   ├── resolvers
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── abstract.py
    │       │   │   │   │   ├── criterion.py
    │       │   │   │   │   ├── exceptions.py
    │       │   │   │   │   └── resolution.py
    │       │   │   │   └── structs.py
    │       │   │   ├── rich
    │       │   │   │   ├── LICENSE
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── __main__.py
    │       │   │   │   ├── _cell_widths.py
    │       │   │   │   ├── _emoji_codes.py
    │       │   │   │   ├── _emoji_replace.py
    │       │   │   │   ├── _export_format.py
    │       │   │   │   ├── _extension.py
    │       │   │   │   ├── _fileno.py
    │       │   │   │   ├── _inspect.py
    │       │   │   │   ├── _log_render.py
    │       │   │   │   ├── _loop.py
    │       │   │   │   ├── _null_file.py
    │       │   │   │   ├── _palettes.py
    │       │   │   │   ├── _pick.py
    │       │   │   │   ├── _ratio.py
    │       │   │   │   ├── _spinners.py
    │       │   │   │   ├── _stack.py
    │       │   │   │   ├── _timer.py
    │       │   │   │   ├── _win32_console.py
    │       │   │   │   ├── _windows.py
    │       │   │   │   ├── _windows_renderer.py
    │       │   │   │   ├── _wrap.py
    │       │   │   │   ├── abc.py
    │       │   │   │   ├── align.py
    │       │   │   │   ├── ansi.py
    │       │   │   │   ├── bar.py
    │       │   │   │   ├── box.py
    │       │   │   │   ├── cells.py
    │       │   │   │   ├── color.py
    │       │   │   │   ├── color_triplet.py
    │       │   │   │   ├── columns.py
    │       │   │   │   ├── console.py
    │       │   │   │   ├── constrain.py
    │       │   │   │   ├── containers.py
    │       │   │   │   ├── control.py
    │       │   │   │   ├── default_styles.py
    │       │   │   │   ├── diagnose.py
    │       │   │   │   ├── emoji.py
    │       │   │   │   ├── errors.py
    │       │   │   │   ├── file_proxy.py
    │       │   │   │   ├── filesize.py
    │       │   │   │   ├── highlighter.py
    │       │   │   │   ├── json.py
    │       │   │   │   ├── jupyter.py
    │       │   │   │   ├── layout.py
    │       │   │   │   ├── live.py
    │       │   │   │   ├── live_render.py
    │       │   │   │   ├── logging.py
    │       │   │   │   ├── markup.py
    │       │   │   │   ├── measure.py
    │       │   │   │   ├── padding.py
    │       │   │   │   ├── pager.py
    │       │   │   │   ├── palette.py
    │       │   │   │   ├── panel.py
    │       │   │   │   ├── pretty.py
    │       │   │   │   ├── progress.py
    │       │   │   │   ├── progress_bar.py
    │       │   │   │   ├── prompt.py
    │       │   │   │   ├── protocol.py
    │       │   │   │   ├── py.typed
    │       │   │   │   ├── region.py
    │       │   │   │   ├── repr.py
    │       │   │   │   ├── rule.py
    │       │   │   │   ├── scope.py
    │       │   │   │   ├── screen.py
    │       │   │   │   ├── segment.py
    │       │   │   │   ├── spinner.py
    │       │   │   │   ├── status.py
    │       │   │   │   ├── style.py
    │       │   │   │   ├── styled.py
    │       │   │   │   ├── syntax.py
    │       │   │   │   ├── table.py
    │       │   │   │   ├── terminal_theme.py
    │       │   │   │   ├── text.py
    │       │   │   │   ├── theme.py
    │       │   │   │   ├── themes.py
    │       │   │   │   ├── traceback.py
    │       │   │   │   └── tree.py
    │       │   │   ├── tomli
    │       │   │   │   ├── LICENSE
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _parser.py
    │       │   │   │   ├── _re.py
    │       │   │   │   ├── _types.py
    │       │   │   │   └── py.typed
    │       │   │   ├── tomli_w
    │       │   │   │   ├── LICENSE
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _writer.py
    │       │   │   │   └── py.typed
    │       │   │   ├── truststore
    │       │   │   │   ├── LICENSE
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _api.py
    │       │   │   │   ├── _macos.py
    │       │   │   │   ├── _openssl.py
    │       │   │   │   ├── _ssl_constants.py
    │       │   │   │   ├── _windows.py
    │       │   │   │   └── py.typed
    │       │   │   ├── urllib3
    │       │   │   │   ├── LICENSE.txt
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _collections.py
    │       │   │   │   ├── _version.py
    │       │   │   │   ├── connection.py
    │       │   │   │   ├── connectionpool.py
    │       │   │   │   ├── contrib
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── _appengine_environ.py
    │       │   │   │   │   ├── _securetransport
    │       │   │   │   │   │   ├── __init__.py
    │       │   │   │   │   │   ├── bindings.py
    │       │   │   │   │   │   └── low_level.py
    │       │   │   │   │   ├── appengine.py
    │       │   │   │   │   ├── ntlmpool.py
    │       │   │   │   │   ├── pyopenssl.py
    │       │   │   │   │   ├── securetransport.py
    │       │   │   │   │   └── socks.py
    │       │   │   │   ├── exceptions.py
    │       │   │   │   ├── fields.py
    │       │   │   │   ├── filepost.py
    │       │   │   │   ├── packages
    │       │   │   │   │   ├── __init__.py
    │       │   │   │   │   ├── backports
    │       │   │   │   │   │   ├── __init__.py
    │       │   │   │   │   │   ├── makefile.py
    │       │   │   │   │   │   └── weakref_finalize.py
    │       │   │   │   │   └── six.py
    │       │   │   │   ├── poolmanager.py
    │       │   │   │   ├── request.py
    │       │   │   │   ├── response.py
    │       │   │   │   └── util
    │       │   │   │       ├── __init__.py
    │       │   │   │       ├── connection.py
    │       │   │   │       ├── proxy.py
    │       │   │   │       ├── queue.py
    │       │   │   │       ├── request.py
    │       │   │   │       ├── response.py
    │       │   │   │       ├── retry.py
    │       │   │   │       ├── ssl_.py
    │       │   │   │       ├── ssl_match_hostname.py
    │       │   │   │       ├── ssltransport.py
    │       │   │   │       ├── timeout.py
    │       │   │   │       ├── url.py
    │       │   │   │       └── wait.py
    │       │   │   └── vendor.txt
    │       │   └── py.typed
    │       ├── pip-26.0.1.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   ├── WHEEL
    │       │   ├── entry_points.txt
    │       │   └── licenses
    │       │       ├── AUTHORS.txt
    │       │       ├── LICENSE.txt
    │       │       └── src
    │       │           └── pip
    │       │               └── _vendor
    │       │                   ├── cachecontrol
    │       │                   │   └── LICENSE.txt
    │       │                   ├── certifi
    │       │                   │   └── LICENSE
    │       │                   ├── dependency_groups
    │       │                   │   └── LICENSE.txt
    │       │                   ├── distlib
    │       │                   │   └── LICENSE.txt
    │       │                   ├── distro
    │       │                   │   └── LICENSE
    │       │                   ├── idna
    │       │                   │   └── LICENSE.md
    │       │                   ├── msgpack
    │       │                   │   └── COPYING
    │       │                   ├── packaging
    │       │                   │   ├── LICENSE
    │       │                   │   ├── LICENSE.APACHE
    │       │                   │   └── LICENSE.BSD
    │       │                   ├── pkg_resources
    │       │                   │   └── LICENSE
    │       │                   ├── platformdirs
    │       │                   │   └── LICENSE
    │       │                   ├── pygments
    │       │                   │   └── LICENSE
    │       │                   ├── pyproject_hooks
    │       │                   │   └── LICENSE
    │       │                   ├── requests
    │       │                   │   └── LICENSE
    │       │                   ├── resolvelib
    │       │                   │   └── LICENSE
    │       │                   ├── rich
    │       │                   │   └── LICENSE
    │       │                   ├── tomli
    │       │                   │   └── LICENSE
    │       │                   ├── tomli_w
    │       │                   │   └── LICENSE
    │       │                   ├── truststore
    │       │                   │   └── LICENSE
    │       │                   └── urllib3
    │       │                       └── LICENSE.txt
    │       ├── pygments
    │       │   ├── __init__.py
    │       │   ├── __main__.py
    │       │   ├── cmdline.py
    │       │   ├── console.py
    │       │   ├── filter.py
    │       │   ├── filters
    │       │   │   └── __init__.py
    │       │   ├── formatter.py
    │       │   ├── formatters
    │       │   │   ├── __init__.py
    │       │   │   ├── _mapping.py
    │       │   │   ├── bbcode.py
    │       │   │   ├── groff.py
    │       │   │   ├── html.py
    │       │   │   ├── img.py
    │       │   │   ├── irc.py
    │       │   │   ├── latex.py
    │       │   │   ├── other.py
    │       │   │   ├── pangomarkup.py
    │       │   │   ├── rtf.py
    │       │   │   ├── svg.py
    │       │   │   ├── terminal.py
    │       │   │   └── terminal256.py
    │       │   ├── lexer.py
    │       │   ├── lexers
    │       │   │   ├── __init__.py
    │       │   │   ├── _ada_builtins.py
    │       │   │   ├── _asy_builtins.py
    │       │   │   ├── _cl_builtins.py
    │       │   │   ├── _cocoa_builtins.py
    │       │   │   ├── _csound_builtins.py
    │       │   │   ├── _css_builtins.py
    │       │   │   ├── _googlesql_builtins.py
    │       │   │   ├── _julia_builtins.py
    │       │   │   ├── _lasso_builtins.py
    │       │   │   ├── _lilypond_builtins.py
    │       │   │   ├── _lua_builtins.py
    │       │   │   ├── _luau_builtins.py
    │       │   │   ├── _mapping.py
    │       │   │   ├── _mql_builtins.py
    │       │   │   ├── _mysql_builtins.py
    │       │   │   ├── _openedge_builtins.py
    │       │   │   ├── _php_builtins.py
    │       │   │   ├── _postgres_builtins.py
    │       │   │   ├── _qlik_builtins.py
    │       │   │   ├── _scheme_builtins.py
    │       │   │   ├── _scilab_builtins.py
    │       │   │   ├── _sourcemod_builtins.py
    │       │   │   ├── _sql_builtins.py
    │       │   │   ├── _stan_builtins.py
    │       │   │   ├── _stata_builtins.py
    │       │   │   ├── _tsql_builtins.py
    │       │   │   ├── _usd_builtins.py
    │       │   │   ├── _vbscript_builtins.py
    │       │   │   ├── _vim_builtins.py
    │       │   │   ├── actionscript.py
    │       │   │   ├── ada.py
    │       │   │   ├── agile.py
    │       │   │   ├── algebra.py
    │       │   │   ├── ambient.py
    │       │   │   ├── amdgpu.py
    │       │   │   ├── ampl.py
    │       │   │   ├── apdlexer.py
    │       │   │   ├── apl.py
    │       │   │   ├── archetype.py
    │       │   │   ├── arrow.py
    │       │   │   ├── arturo.py
    │       │   │   ├── asc.py
    │       │   │   ├── asm.py
    │       │   │   ├── asn1.py
    │       │   │   ├── automation.py
    │       │   │   ├── bare.py
    │       │   │   ├── basic.py
    │       │   │   ├── bdd.py
    │       │   │   ├── berry.py
    │       │   │   ├── bibtex.py
    │       │   │   ├── blueprint.py
    │       │   │   ├── boa.py
    │       │   │   ├── bqn.py
    │       │   │   ├── business.py
    │       │   │   ├── c_cpp.py
    │       │   │   ├── c_like.py
    │       │   │   ├── capnproto.py
    │       │   │   ├── carbon.py
    │       │   │   ├── cddl.py
    │       │   │   ├── chapel.py
    │       │   │   ├── clean.py
    │       │   │   ├── codeql.py
    │       │   │   ├── comal.py
    │       │   │   ├── compiled.py
    │       │   │   ├── configs.py
    │       │   │   ├── console.py
    │       │   │   ├── cplint.py
    │       │   │   ├── crystal.py
    │       │   │   ├── csound.py
    │       │   │   ├── css.py
    │       │   │   ├── d.py
    │       │   │   ├── dalvik.py
    │       │   │   ├── data.py
    │       │   │   ├── dax.py
    │       │   │   ├── devicetree.py
    │       │   │   ├── diff.py
    │       │   │   ├── dns.py
    │       │   │   ├── dotnet.py
    │       │   │   ├── dsls.py
    │       │   │   ├── dylan.py
    │       │   │   ├── ecl.py
    │       │   │   ├── eiffel.py
    │       │   │   ├── elm.py
    │       │   │   ├── elpi.py
    │       │   │   ├── email.py
    │       │   │   ├── erlang.py
    │       │   │   ├── esoteric.py
    │       │   │   ├── ezhil.py
    │       │   │   ├── factor.py
    │       │   │   ├── fantom.py
    │       │   │   ├── felix.py
    │       │   │   ├── fift.py
    │       │   │   ├── floscript.py
    │       │   │   ├── forth.py
    │       │   │   ├── fortran.py
    │       │   │   ├── foxpro.py
    │       │   │   ├── freefem.py
    │       │   │   ├── func.py
    │       │   │   ├── functional.py
    │       │   │   ├── futhark.py
    │       │   │   ├── gcodelexer.py
    │       │   │   ├── gdscript.py
    │       │   │   ├── gleam.py
    │       │   │   ├── go.py
    │       │   │   ├── grammar_notation.py
    │       │   │   ├── graph.py
    │       │   │   ├── graphics.py
    │       │   │   ├── graphql.py
    │       │   │   ├── graphviz.py
    │       │   │   ├── gsql.py
    │       │   │   ├── hare.py
    │       │   │   ├── haskell.py
    │       │   │   ├── haxe.py
    │       │   │   ├── hdl.py
    │       │   │   ├── hexdump.py
    │       │   │   ├── html.py
    │       │   │   ├── idl.py
    │       │   │   ├── igor.py
    │       │   │   ├── inferno.py
    │       │   │   ├── installers.py
    │       │   │   ├── int_fiction.py
    │       │   │   ├── iolang.py
    │       │   │   ├── j.py
    │       │   │   ├── javascript.py
    │       │   │   ├── jmespath.py
    │       │   │   ├── jslt.py
    │       │   │   ├── json5.py
    │       │   │   ├── jsonnet.py
    │       │   │   ├── jsx.py
    │       │   │   ├── julia.py
    │       │   │   ├── jvm.py
    │       │   │   ├── kuin.py
    │       │   │   ├── kusto.py
    │       │   │   ├── ldap.py
    │       │   │   ├── lean.py
    │       │   │   ├── lilypond.py
    │       │   │   ├── lisp.py
    │       │   │   ├── macaulay2.py
    │       │   │   ├── make.py
    │       │   │   ├── maple.py
    │       │   │   ├── markup.py
    │       │   │   ├── math.py
    │       │   │   ├── matlab.py
    │       │   │   ├── maxima.py
    │       │   │   ├── meson.py
    │       │   │   ├── mime.py
    │       │   │   ├── minecraft.py
    │       │   │   ├── mips.py
    │       │   │   ├── ml.py
    │       │   │   ├── modeling.py
    │       │   │   ├── modula2.py
    │       │   │   ├── mojo.py
    │       │   │   ├── monte.py
    │       │   │   ├── mosel.py
    │       │   │   ├── ncl.py
    │       │   │   ├── nimrod.py
    │       │   │   ├── nit.py
    │       │   │   ├── nix.py
    │       │   │   ├── numbair.py
    │       │   │   ├── oberon.py
    │       │   │   ├── objective.py
    │       │   │   ├── ooc.py
    │       │   │   ├── openscad.py
    │       │   │   ├── other.py
    │       │   │   ├── parasail.py
    │       │   │   ├── parsers.py
    │       │   │   ├── pascal.py
    │       │   │   ├── pawn.py
    │       │   │   ├── pddl.py
    │       │   │   ├── perl.py
    │       │   │   ├── phix.py
    │       │   │   ├── php.py
    │       │   │   ├── pointless.py
    │       │   │   ├── pony.py
    │       │   │   ├── praat.py
    │       │   │   ├── procfile.py
    │       │   │   ├── prolog.py
    │       │   │   ├── promql.py
    │       │   │   ├── prql.py
    │       │   │   ├── ptx.py
    │       │   │   ├── python.py
    │       │   │   ├── q.py
    │       │   │   ├── qlik.py
    │       │   │   ├── qvt.py
    │       │   │   ├── r.py
    │       │   │   ├── rdf.py
    │       │   │   ├── rebol.py
    │       │   │   ├── rego.py
    │       │   │   ├── resource.py
    │       │   │   ├── ride.py
    │       │   │   ├── rita.py
    │       │   │   ├── rnc.py
    │       │   │   ├── roboconf.py
    │       │   │   ├── robotframework.py
    │       │   │   ├── ruby.py
    │       │   │   ├── rust.py
    │       │   │   ├── sas.py
    │       │   │   ├── savi.py
    │       │   │   ├── scdoc.py
    │       │   │   ├── scripting.py
    │       │   │   ├── sgf.py
    │       │   │   ├── shell.py
    │       │   │   ├── sieve.py
    │       │   │   ├── slash.py
    │       │   │   ├── smalltalk.py
    │       │   │   ├── smithy.py
    │       │   │   ├── smv.py
    │       │   │   ├── snobol.py
    │       │   │   ├── solidity.py
    │       │   │   ├── soong.py
    │       │   │   ├── sophia.py
    │       │   │   ├── special.py
    │       │   │   ├── spice.py
    │       │   │   ├── sql.py
    │       │   │   ├── srcinfo.py
    │       │   │   ├── stata.py
    │       │   │   ├── supercollider.py
    │       │   │   ├── tablegen.py
    │       │   │   ├── tact.py
    │       │   │   ├── tal.py
    │       │   │   ├── tcl.py
    │       │   │   ├── teal.py
    │       │   │   ├── templates.py
    │       │   │   ├── teraterm.py
    │       │   │   ├── testing.py
    │       │   │   ├── text.py
    │       │   │   ├── textedit.py
    │       │   │   ├── textfmts.py
    │       │   │   ├── theorem.py
    │       │   │   ├── thingsdb.py
    │       │   │   ├── tlb.py
    │       │   │   ├── tls.py
    │       │   │   ├── tnt.py
    │       │   │   ├── trafficscript.py
    │       │   │   ├── typoscript.py
    │       │   │   ├── typst.py
    │       │   │   ├── ul4.py
    │       │   │   ├── unicon.py
    │       │   │   ├── urbi.py
    │       │   │   ├── usd.py
    │       │   │   ├── varnish.py
    │       │   │   ├── verification.py
    │       │   │   ├── verifpal.py
    │       │   │   ├── vip.py
    │       │   │   ├── vyper.py
    │       │   │   ├── web.py
    │       │   │   ├── webassembly.py
    │       │   │   ├── webidl.py
    │       │   │   ├── webmisc.py
    │       │   │   ├── wgsl.py
    │       │   │   ├── whiley.py
    │       │   │   ├── wowtoc.py
    │       │   │   ├── wren.py
    │       │   │   ├── x10.py
    │       │   │   ├── xorg.py
    │       │   │   ├── yang.py
    │       │   │   ├── yara.py
    │       │   │   └── zig.py
    │       │   ├── modeline.py
    │       │   ├── plugin.py
    │       │   ├── regexopt.py
    │       │   ├── scanner.py
    │       │   ├── sphinxext.py
    │       │   ├── style.py
    │       │   ├── styles
    │       │   │   ├── __init__.py
    │       │   │   ├── _mapping.py
    │       │   │   ├── abap.py
    │       │   │   ├── algol.py
    │       │   │   ├── algol_nu.py
    │       │   │   ├── arduino.py
    │       │   │   ├── autumn.py
    │       │   │   ├── borland.py
    │       │   │   ├── bw.py
    │       │   │   ├── coffee.py
    │       │   │   ├── colorful.py
    │       │   │   ├── default.py
    │       │   │   ├── dracula.py
    │       │   │   ├── emacs.py
    │       │   │   ├── friendly.py
    │       │   │   ├── friendly_grayscale.py
    │       │   │   ├── fruity.py
    │       │   │   ├── gh_dark.py
    │       │   │   ├── gruvbox.py
    │       │   │   ├── igor.py
    │       │   │   ├── inkpot.py
    │       │   │   ├── lightbulb.py
    │       │   │   ├── lilypond.py
    │       │   │   ├── lovelace.py
    │       │   │   ├── manni.py
    │       │   │   ├── material.py
    │       │   │   ├── monokai.py
    │       │   │   ├── murphy.py
    │       │   │   ├── native.py
    │       │   │   ├── nord.py
    │       │   │   ├── onedark.py
    │       │   │   ├── paraiso_dark.py
    │       │   │   ├── paraiso_light.py
    │       │   │   ├── pastie.py
    │       │   │   ├── perldoc.py
    │       │   │   ├── rainbow_dash.py
    │       │   │   ├── rrt.py
    │       │   │   ├── sas.py
    │       │   │   ├── solarized.py
    │       │   │   ├── staroffice.py
    │       │   │   ├── stata_dark.py
    │       │   │   ├── stata_light.py
    │       │   │   ├── tango.py
    │       │   │   ├── trac.py
    │       │   │   ├── vim.py
    │       │   │   ├── vs.py
    │       │   │   ├── xcode.py
    │       │   │   └── zenburn.py
    │       │   ├── token.py
    │       │   ├── unistring.py
    │       │   └── util.py
    │       ├── pygments-2.19.2.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   ├── entry_points.txt
    │       │   └── licenses
    │       │       ├── AUTHORS
    │       │       └── LICENSE
    │       ├── python_dateutil-2.9.0.post0.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   ├── top_level.txt
    │       │   └── zip-safe
    │       ├── python_dotenv-1.0.0.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   ├── WHEEL
    │       │   ├── entry_points.txt
    │       │   └── top_level.txt
    │       ├── reportlab
    │       │   ├── __init__.py
    │       │   ├── fonts
    │       │   │   ├── 00readme.txt
    │       │   │   ├── DarkGarden-changelog.txt
    │       │   │   ├── DarkGarden-copying-gpl.txt
    │       │   │   ├── DarkGarden-copying.txt
    │       │   │   ├── DarkGarden-readme.txt
    │       │   │   ├── DarkGarden.sfd
    │       │   │   ├── DarkGardenMK.afm
    │       │   │   ├── DarkGardenMK.pfb
    │       │   │   ├── Vera.ttf
    │       │   │   ├── VeraBI.ttf
    │       │   │   ├── VeraBd.ttf
    │       │   │   ├── VeraIt.ttf
    │       │   │   ├── _a______.pfb
    │       │   │   ├── _ab_____.pfb
    │       │   │   ├── _abi____.pfb
    │       │   │   ├── _ai_____.pfb
    │       │   │   ├── _eb_____.pfb
    │       │   │   ├── _ebi____.pfb
    │       │   │   ├── _ei_____.pfb
    │       │   │   ├── _er_____.pfb
    │       │   │   ├── bitstream-vera-license.txt
    │       │   │   ├── callig15.afm
    │       │   │   ├── callig15.pfb
    │       │   │   ├── cob_____.pfb
    │       │   │   ├── cobo____.pfb
    │       │   │   ├── com_____.pfb
    │       │   │   ├── coo_____.pfb
    │       │   │   ├── hb-test.ttf
    │       │   │   ├── sy______.pfb
    │       │   │   ├── zd______.pfb
    │       │   │   ├── zx______.pfb
    │       │   │   └── zy______.pfb
    │       │   ├── graphics
    │       │   │   ├── __init__.py
    │       │   │   ├── barcode
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── code128.py
    │       │   │   │   ├── code39.py
    │       │   │   │   ├── code93.py
    │       │   │   │   ├── common.py
    │       │   │   │   ├── dmtx.py
    │       │   │   │   ├── eanbc.py
    │       │   │   │   ├── ecc200datamatrix.py
    │       │   │   │   ├── fourstate.py
    │       │   │   │   ├── lto.py
    │       │   │   │   ├── qr.py
    │       │   │   │   ├── qrencoder.py
    │       │   │   │   ├── test.py
    │       │   │   │   ├── usps.py
    │       │   │   │   ├── usps4s.py
    │       │   │   │   └── widgets.py
    │       │   │   ├── charts
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── areas.py
    │       │   │   │   ├── axes.py
    │       │   │   │   ├── barcharts.py
    │       │   │   │   ├── dotbox.py
    │       │   │   │   ├── doughnut.py
    │       │   │   │   ├── legends.py
    │       │   │   │   ├── linecharts.py
    │       │   │   │   ├── lineplots.py
    │       │   │   │   ├── markers.py
    │       │   │   │   ├── piecharts.py
    │       │   │   │   ├── slidebox.py
    │       │   │   │   ├── spider.py
    │       │   │   │   ├── textlabels.py
    │       │   │   │   ├── utils.py
    │       │   │   │   └── utils3d.py
    │       │   │   ├── renderPDF.py
    │       │   │   ├── renderPM.py
    │       │   │   ├── renderPS.py
    │       │   │   ├── renderSVG.py
    │       │   │   ├── renderbase.py
    │       │   │   ├── samples
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── bubble.py
    │       │   │   │   ├── clustered_bar.py
    │       │   │   │   ├── clustered_column.py
    │       │   │   │   ├── excelcolors.py
    │       │   │   │   ├── exploded_pie.py
    │       │   │   │   ├── filled_radar.py
    │       │   │   │   ├── line_chart.py
    │       │   │   │   ├── linechart_with_markers.py
    │       │   │   │   ├── radar.py
    │       │   │   │   ├── runall.py
    │       │   │   │   ├── scatter.py
    │       │   │   │   ├── scatter_lines.py
    │       │   │   │   ├── scatter_lines_markers.py
    │       │   │   │   ├── simple_pie.py
    │       │   │   │   ├── stacked_bar.py
    │       │   │   │   └── stacked_column.py
    │       │   │   ├── shapes.py
    │       │   │   ├── svgpath.py
    │       │   │   ├── testdrawings.py
    │       │   │   ├── testshapes.py
    │       │   │   ├── transform.py
    │       │   │   ├── utils.py
    │       │   │   ├── widgetbase.py
    │       │   │   └── widgets
    │       │   │       ├── __init__.py
    │       │   │       ├── adjustableArrow.py
    │       │   │       ├── eventcal.py
    │       │   │       ├── flags.py
    │       │   │       ├── grids.py
    │       │   │       ├── markers.py
    │       │   │       ├── signsandsymbols.py
    │       │   │       └── table.py
    │       │   ├── lib
    │       │   │   ├── PyFontify.py
    │       │   │   ├── __init__.py
    │       │   │   ├── abag.py
    │       │   │   ├── arciv.py
    │       │   │   ├── attrmap.py
    │       │   │   ├── boxstuff.py
    │       │   │   ├── codecharts.py
    │       │   │   ├── colors.py
    │       │   │   ├── corp.py
    │       │   │   ├── enums.py
    │       │   │   ├── extformat.py
    │       │   │   ├── fontfinder.py
    │       │   │   ├── fonts.py
    │       │   │   ├── formatters.py
    │       │   │   ├── geomutils.py
    │       │   │   ├── logger.py
    │       │   │   ├── normalDate.py
    │       │   │   ├── pagesizes.py
    │       │   │   ├── pdfencrypt.py
    │       │   │   ├── pygments2xpre.py
    │       │   │   ├── randomtext.py
    │       │   │   ├── rl_accel.py
    │       │   │   ├── rl_safe_eval.py
    │       │   │   ├── rltempfile.py
    │       │   │   ├── rparsexml.py
    │       │   │   ├── sequencer.py
    │       │   │   ├── styles.py
    │       │   │   ├── testutils.py
    │       │   │   ├── textsplit.py
    │       │   │   ├── units.py
    │       │   │   ├── utils.py
    │       │   │   ├── validators.py
    │       │   │   └── yaml.py
    │       │   ├── pdfbase
    │       │   │   ├── __init__.py
    │       │   │   ├── _can_cmap_data.py
    │       │   │   ├── _cidfontdata.py
    │       │   │   ├── _fontdata.py
    │       │   │   ├── _fontdata_enc_macexpert.py
    │       │   │   ├── _fontdata_enc_macroman.py
    │       │   │   ├── _fontdata_enc_pdfdoc.py
    │       │   │   ├── _fontdata_enc_standard.py
    │       │   │   ├── _fontdata_enc_symbol.py
    │       │   │   ├── _fontdata_enc_winansi.py
    │       │   │   ├── _fontdata_enc_zapfdingbats.py
    │       │   │   ├── _fontdata_widths_courier.py
    │       │   │   ├── _fontdata_widths_courierbold.py
    │       │   │   ├── _fontdata_widths_courierboldoblique.py
    │       │   │   ├── _fontdata_widths_courieroblique.py
    │       │   │   ├── _fontdata_widths_helvetica.py
    │       │   │   ├── _fontdata_widths_helveticabold.py
    │       │   │   ├── _fontdata_widths_helveticaboldoblique.py
    │       │   │   ├── _fontdata_widths_helveticaoblique.py
    │       │   │   ├── _fontdata_widths_symbol.py
    │       │   │   ├── _fontdata_widths_timesbold.py
    │       │   │   ├── _fontdata_widths_timesbolditalic.py
    │       │   │   ├── _fontdata_widths_timesitalic.py
    │       │   │   ├── _fontdata_widths_timesroman.py
    │       │   │   ├── _fontdata_widths_zapfdingbats.py
    │       │   │   ├── _glyphlist.py
    │       │   │   ├── acroform.py
    │       │   │   ├── cidfonts.py
    │       │   │   ├── pdfdoc.py
    │       │   │   ├── pdfform.py
    │       │   │   ├── pdfmetrics.py
    │       │   │   ├── pdfpattern.py
    │       │   │   ├── pdfutils.py
    │       │   │   ├── rl_codecs.py
    │       │   │   └── ttfonts.py
    │       │   ├── pdfgen
    │       │   │   ├── __init__.py
    │       │   │   ├── canvas.py
    │       │   │   ├── pathobject.py
    │       │   │   ├── pdfgeom.py
    │       │   │   ├── pdfimages.py
    │       │   │   └── textobject.py
    │       │   ├── platypus
    │       │   │   ├── __init__.py
    │       │   │   ├── doctemplate.py
    │       │   │   ├── figures.py
    │       │   │   ├── flowables.py
    │       │   │   ├── frames.py
    │       │   │   ├── multicol.py
    │       │   │   ├── para.py
    │       │   │   ├── paragraph.py
    │       │   │   ├── paraparser.py
    │       │   │   ├── tableofcontents.py
    │       │   │   ├── tables.py
    │       │   │   └── xpreformatted.py
    │       │   ├── rl_config.py
    │       │   └── rl_settings.py
    │       ├── reportlab-4.4.10.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   ├── WHEEL
    │       │   ├── licenses
    │       │   │   └── LICENSE
    │       │   └── top_level.txt
    │       ├── rich
    │       │   ├── __init__.py
    │       │   ├── __main__.py
    │       │   ├── _cell_widths.py
    │       │   ├── _emoji_codes.py
    │       │   ├── _emoji_replace.py
    │       │   ├── _export_format.py
    │       │   ├── _extension.py
    │       │   ├── _fileno.py
    │       │   ├── _inspect.py
    │       │   ├── _log_render.py
    │       │   ├── _loop.py
    │       │   ├── _null_file.py
    │       │   ├── _palettes.py
    │       │   ├── _pick.py
    │       │   ├── _ratio.py
    │       │   ├── _spinners.py
    │       │   ├── _stack.py
    │       │   ├── _timer.py
    │       │   ├── _win32_console.py
    │       │   ├── _windows.py
    │       │   ├── _windows_renderer.py
    │       │   ├── _wrap.py
    │       │   ├── abc.py
    │       │   ├── align.py
    │       │   ├── ansi.py
    │       │   ├── bar.py
    │       │   ├── box.py
    │       │   ├── cells.py
    │       │   ├── color.py
    │       │   ├── color_triplet.py
    │       │   ├── columns.py
    │       │   ├── console.py
    │       │   ├── constrain.py
    │       │   ├── containers.py
    │       │   ├── control.py
    │       │   ├── default_styles.py
    │       │   ├── diagnose.py
    │       │   ├── emoji.py
    │       │   ├── errors.py
    │       │   ├── file_proxy.py
    │       │   ├── filesize.py
    │       │   ├── highlighter.py
    │       │   ├── json.py
    │       │   ├── jupyter.py
    │       │   ├── layout.py
    │       │   ├── live.py
    │       │   ├── live_render.py
    │       │   ├── logging.py
    │       │   ├── markdown.py
    │       │   ├── markup.py
    │       │   ├── measure.py
    │       │   ├── padding.py
    │       │   ├── pager.py
    │       │   ├── palette.py
    │       │   ├── panel.py
    │       │   ├── pretty.py
    │       │   ├── progress.py
    │       │   ├── progress_bar.py
    │       │   ├── prompt.py
    │       │   ├── protocol.py
    │       │   ├── py.typed
    │       │   ├── region.py
    │       │   ├── repr.py
    │       │   ├── rule.py
    │       │   ├── scope.py
    │       │   ├── screen.py
    │       │   ├── segment.py
    │       │   ├── spinner.py
    │       │   ├── status.py
    │       │   ├── style.py
    │       │   ├── styled.py
    │       │   ├── syntax.py
    │       │   ├── table.py
    │       │   ├── terminal_theme.py
    │       │   ├── text.py
    │       │   ├── theme.py
    │       │   ├── themes.py
    │       │   ├── traceback.py
    │       │   └── tree.py
    │       ├── rich-13.9.4.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   └── WHEEL
    │       ├── six-1.17.0.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   └── top_level.txt
    │       ├── six.py
    │       ├── sqlalchemy
    │       │   ├── __init__.py
    │       │   ├── connectors
    │       │   │   ├── __init__.py
    │       │   │   └── pyodbc.py
    │       │   ├── cyextension
    │       │   │   ├── __init__.py
    │       │   │   ├── collections.pyx
    │       │   │   ├── immutabledict.pxd
    │       │   │   ├── immutabledict.pyx
    │       │   │   ├── processors.pyx
    │       │   │   ├── resultproxy.pyx
    │       │   │   └── util.pyx
    │       │   ├── dialects
    │       │   │   ├── __init__.py
    │       │   │   ├── _typing.py
    │       │   │   ├── mssql
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── information_schema.py
    │       │   │   │   ├── json.py
    │       │   │   │   ├── provision.py
    │       │   │   │   ├── pymssql.py
    │       │   │   │   └── pyodbc.py
    │       │   │   ├── mysql
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── aiomysql.py
    │       │   │   │   ├── asyncmy.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── cymysql.py
    │       │   │   │   ├── dml.py
    │       │   │   │   ├── enumerated.py
    │       │   │   │   ├── expression.py
    │       │   │   │   ├── json.py
    │       │   │   │   ├── mariadb.py
    │       │   │   │   ├── mariadbconnector.py
    │       │   │   │   ├── mysqlconnector.py
    │       │   │   │   ├── mysqldb.py
    │       │   │   │   ├── provision.py
    │       │   │   │   ├── pymysql.py
    │       │   │   │   ├── pyodbc.py
    │       │   │   │   ├── reflection.py
    │       │   │   │   ├── reserved_words.py
    │       │   │   │   └── types.py
    │       │   │   ├── oracle
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── cx_oracle.py
    │       │   │   │   ├── dictionary.py
    │       │   │   │   ├── oracledb.py
    │       │   │   │   ├── provision.py
    │       │   │   │   └── types.py
    │       │   │   ├── postgresql
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── _psycopg_common.py
    │       │   │   │   ├── array.py
    │       │   │   │   ├── asyncpg.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── dml.py
    │       │   │   │   ├── ext.py
    │       │   │   │   ├── hstore.py
    │       │   │   │   ├── json.py
    │       │   │   │   ├── named_types.py
    │       │   │   │   ├── operators.py
    │       │   │   │   ├── pg8000.py
    │       │   │   │   ├── pg_catalog.py
    │       │   │   │   ├── provision.py
    │       │   │   │   ├── psycopg.py
    │       │   │   │   ├── psycopg2.py
    │       │   │   │   ├── psycopg2cffi.py
    │       │   │   │   ├── ranges.py
    │       │   │   │   └── types.py
    │       │   │   ├── sqlite
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── aiosqlite.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── dml.py
    │       │   │   │   ├── json.py
    │       │   │   │   ├── provision.py
    │       │   │   │   ├── pysqlcipher.py
    │       │   │   │   └── pysqlite.py
    │       │   │   └── type_migration_guidelines.txt
    │       │   ├── engine
    │       │   │   ├── __init__.py
    │       │   │   ├── _py_processors.py
    │       │   │   ├── _py_row.py
    │       │   │   ├── _py_util.py
    │       │   │   ├── base.py
    │       │   │   ├── characteristics.py
    │       │   │   ├── create.py
    │       │   │   ├── cursor.py
    │       │   │   ├── default.py
    │       │   │   ├── events.py
    │       │   │   ├── interfaces.py
    │       │   │   ├── mock.py
    │       │   │   ├── processors.py
    │       │   │   ├── reflection.py
    │       │   │   ├── result.py
    │       │   │   ├── row.py
    │       │   │   ├── strategies.py
    │       │   │   ├── url.py
    │       │   │   └── util.py
    │       │   ├── event
    │       │   │   ├── __init__.py
    │       │   │   ├── api.py
    │       │   │   ├── attr.py
    │       │   │   ├── base.py
    │       │   │   ├── legacy.py
    │       │   │   └── registry.py
    │       │   ├── events.py
    │       │   ├── exc.py
    │       │   ├── ext
    │       │   │   ├── __init__.py
    │       │   │   ├── associationproxy.py
    │       │   │   ├── asyncio
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── engine.py
    │       │   │   │   ├── exc.py
    │       │   │   │   ├── result.py
    │       │   │   │   ├── scoping.py
    │       │   │   │   └── session.py
    │       │   │   ├── automap.py
    │       │   │   ├── baked.py
    │       │   │   ├── compiler.py
    │       │   │   ├── declarative
    │       │   │   │   ├── __init__.py
    │       │   │   │   └── extensions.py
    │       │   │   ├── horizontal_shard.py
    │       │   │   ├── hybrid.py
    │       │   │   ├── indexable.py
    │       │   │   ├── instrumentation.py
    │       │   │   ├── mutable.py
    │       │   │   ├── mypy
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── apply.py
    │       │   │   │   ├── decl_class.py
    │       │   │   │   ├── infer.py
    │       │   │   │   ├── names.py
    │       │   │   │   ├── plugin.py
    │       │   │   │   └── util.py
    │       │   │   ├── orderinglist.py
    │       │   │   └── serializer.py
    │       │   ├── future
    │       │   │   ├── __init__.py
    │       │   │   └── engine.py
    │       │   ├── inspection.py
    │       │   ├── log.py
    │       │   ├── orm
    │       │   │   ├── __init__.py
    │       │   │   ├── _orm_constructors.py
    │       │   │   ├── _typing.py
    │       │   │   ├── attributes.py
    │       │   │   ├── base.py
    │       │   │   ├── bulk_persistence.py
    │       │   │   ├── clsregistry.py
    │       │   │   ├── collections.py
    │       │   │   ├── context.py
    │       │   │   ├── decl_api.py
    │       │   │   ├── decl_base.py
    │       │   │   ├── dependency.py
    │       │   │   ├── descriptor_props.py
    │       │   │   ├── dynamic.py
    │       │   │   ├── evaluator.py
    │       │   │   ├── events.py
    │       │   │   ├── exc.py
    │       │   │   ├── identity.py
    │       │   │   ├── instrumentation.py
    │       │   │   ├── interfaces.py
    │       │   │   ├── loading.py
    │       │   │   ├── mapped_collection.py
    │       │   │   ├── mapper.py
    │       │   │   ├── path_registry.py
    │       │   │   ├── persistence.py
    │       │   │   ├── properties.py
    │       │   │   ├── query.py
    │       │   │   ├── relationships.py
    │       │   │   ├── scoping.py
    │       │   │   ├── session.py
    │       │   │   ├── state.py
    │       │   │   ├── state_changes.py
    │       │   │   ├── strategies.py
    │       │   │   ├── strategy_options.py
    │       │   │   ├── sync.py
    │       │   │   ├── unitofwork.py
    │       │   │   ├── util.py
    │       │   │   └── writeonly.py
    │       │   ├── pool
    │       │   │   ├── __init__.py
    │       │   │   ├── base.py
    │       │   │   ├── events.py
    │       │   │   └── impl.py
    │       │   ├── py.typed
    │       │   ├── schema.py
    │       │   ├── sql
    │       │   │   ├── __init__.py
    │       │   │   ├── _dml_constructors.py
    │       │   │   ├── _elements_constructors.py
    │       │   │   ├── _orm_types.py
    │       │   │   ├── _py_util.py
    │       │   │   ├── _selectable_constructors.py
    │       │   │   ├── _typing.py
    │       │   │   ├── annotation.py
    │       │   │   ├── base.py
    │       │   │   ├── cache_key.py
    │       │   │   ├── coercions.py
    │       │   │   ├── compiler.py
    │       │   │   ├── crud.py
    │       │   │   ├── ddl.py
    │       │   │   ├── default_comparator.py
    │       │   │   ├── dml.py
    │       │   │   ├── elements.py
    │       │   │   ├── events.py
    │       │   │   ├── expression.py
    │       │   │   ├── functions.py
    │       │   │   ├── lambdas.py
    │       │   │   ├── naming.py
    │       │   │   ├── operators.py
    │       │   │   ├── roles.py
    │       │   │   ├── schema.py
    │       │   │   ├── selectable.py
    │       │   │   ├── sqltypes.py
    │       │   │   ├── traversals.py
    │       │   │   ├── type_api.py
    │       │   │   ├── util.py
    │       │   │   └── visitors.py
    │       │   ├── testing
    │       │   │   ├── __init__.py
    │       │   │   ├── assertions.py
    │       │   │   ├── assertsql.py
    │       │   │   ├── asyncio.py
    │       │   │   ├── config.py
    │       │   │   ├── engines.py
    │       │   │   ├── entities.py
    │       │   │   ├── exclusions.py
    │       │   │   ├── fixtures
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── base.py
    │       │   │   │   ├── mypy.py
    │       │   │   │   ├── orm.py
    │       │   │   │   └── sql.py
    │       │   │   ├── pickleable.py
    │       │   │   ├── plugin
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── bootstrap.py
    │       │   │   │   ├── plugin_base.py
    │       │   │   │   └── pytestplugin.py
    │       │   │   ├── profiling.py
    │       │   │   ├── provision.py
    │       │   │   ├── requirements.py
    │       │   │   ├── schema.py
    │       │   │   ├── suite
    │       │   │   │   ├── __init__.py
    │       │   │   │   ├── test_cte.py
    │       │   │   │   ├── test_ddl.py
    │       │   │   │   ├── test_deprecations.py
    │       │   │   │   ├── test_dialect.py
    │       │   │   │   ├── test_insert.py
    │       │   │   │   ├── test_reflection.py
    │       │   │   │   ├── test_results.py
    │       │   │   │   ├── test_rowcount.py
    │       │   │   │   ├── test_select.py
    │       │   │   │   ├── test_sequence.py
    │       │   │   │   ├── test_types.py
    │       │   │   │   ├── test_unicode_ddl.py
    │       │   │   │   └── test_update_delete.py
    │       │   │   ├── util.py
    │       │   │   └── warnings.py
    │       │   ├── types.py
    │       │   └── util
    │       │       ├── __init__.py
    │       │       ├── _collections.py
    │       │       ├── _concurrency_py3k.py
    │       │       ├── _has_cy.py
    │       │       ├── _py_collections.py
    │       │       ├── compat.py
    │       │       ├── concurrency.py
    │       │       ├── deprecations.py
    │       │       ├── langhelpers.py
    │       │       ├── preloaded.py
    │       │       ├── queue.py
    │       │       ├── tool_support.py
    │       │       ├── topological.py
    │       │       └── typing.py
    │       ├── typing_extensions-4.15.0.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   └── licenses
    │       │       └── LICENSE
    │       ├── typing_extensions.py
    │       ├── tzdata
    │       │   ├── __init__.py
    │       │   ├── zoneinfo
    │       │   │   ├── Africa
    │       │   │   │   ├── Abidjan
    │       │   │   │   ├── Accra
    │       │   │   │   ├── Addis_Ababa
    │       │   │   │   ├── Algiers
    │       │   │   │   ├── Asmara
    │       │   │   │   ├── Asmera
    │       │   │   │   ├── Bamako
    │       │   │   │   ├── Bangui
    │       │   │   │   ├── Banjul
    │       │   │   │   ├── Bissau
    │       │   │   │   ├── Blantyre
    │       │   │   │   ├── Brazzaville
    │       │   │   │   ├── Bujumbura
    │       │   │   │   ├── Cairo
    │       │   │   │   ├── Casablanca
    │       │   │   │   ├── Ceuta
    │       │   │   │   ├── Conakry
    │       │   │   │   ├── Dakar
    │       │   │   │   ├── Dar_es_Salaam
    │       │   │   │   ├── Djibouti
    │       │   │   │   ├── Douala
    │       │   │   │   ├── El_Aaiun
    │       │   │   │   ├── Freetown
    │       │   │   │   ├── Gaborone
    │       │   │   │   ├── Harare
    │       │   │   │   ├── Johannesburg
    │       │   │   │   ├── Juba
    │       │   │   │   ├── Kampala
    │       │   │   │   ├── Khartoum
    │       │   │   │   ├── Kigali
    │       │   │   │   ├── Kinshasa
    │       │   │   │   ├── Lagos
    │       │   │   │   ├── Libreville
    │       │   │   │   ├── Lome
    │       │   │   │   ├── Luanda
    │       │   │   │   ├── Lubumbashi
    │       │   │   │   ├── Lusaka
    │       │   │   │   ├── Malabo
    │       │   │   │   ├── Maputo
    │       │   │   │   ├── Maseru
    │       │   │   │   ├── Mbabane
    │       │   │   │   ├── Mogadishu
    │       │   │   │   ├── Monrovia
    │       │   │   │   ├── Nairobi
    │       │   │   │   ├── Ndjamena
    │       │   │   │   ├── Niamey
    │       │   │   │   ├── Nouakchott
    │       │   │   │   ├── Ouagadougou
    │       │   │   │   ├── Porto-Novo
    │       │   │   │   ├── Sao_Tome
    │       │   │   │   ├── Timbuktu
    │       │   │   │   ├── Tripoli
    │       │   │   │   ├── Tunis
    │       │   │   │   ├── Windhoek
    │       │   │   │   └── __init__.py
    │       │   │   ├── America
    │       │   │   │   ├── Adak
    │       │   │   │   ├── Anchorage
    │       │   │   │   ├── Anguilla
    │       │   │   │   ├── Antigua
    │       │   │   │   ├── Araguaina
    │       │   │   │   ├── Argentina
    │       │   │   │   │   ├── Buenos_Aires
    │       │   │   │   │   ├── Catamarca
    │       │   │   │   │   ├── ComodRivadavia
    │       │   │   │   │   ├── Cordoba
    │       │   │   │   │   ├── Jujuy
    │       │   │   │   │   ├── La_Rioja
    │       │   │   │   │   ├── Mendoza
    │       │   │   │   │   ├── Rio_Gallegos
    │       │   │   │   │   ├── Salta
    │       │   │   │   │   ├── San_Juan
    │       │   │   │   │   ├── San_Luis
    │       │   │   │   │   ├── Tucuman
    │       │   │   │   │   ├── Ushuaia
    │       │   │   │   │   └── __init__.py
    │       │   │   │   ├── Aruba
    │       │   │   │   ├── Asuncion
    │       │   │   │   ├── Atikokan
    │       │   │   │   ├── Atka
    │       │   │   │   ├── Bahia
    │       │   │   │   ├── Bahia_Banderas
    │       │   │   │   ├── Barbados
    │       │   │   │   ├── Belem
    │       │   │   │   ├── Belize
    │       │   │   │   ├── Blanc-Sablon
    │       │   │   │   ├── Boa_Vista
    │       │   │   │   ├── Bogota
    │       │   │   │   ├── Boise
    │       │   │   │   ├── Buenos_Aires
    │       │   │   │   ├── Cambridge_Bay
    │       │   │   │   ├── Campo_Grande
    │       │   │   │   ├── Cancun
    │       │   │   │   ├── Caracas
    │       │   │   │   ├── Catamarca
    │       │   │   │   ├── Cayenne
    │       │   │   │   ├── Cayman
    │       │   │   │   ├── Chicago
    │       │   │   │   ├── Chihuahua
    │       │   │   │   ├── Ciudad_Juarez
    │       │   │   │   ├── Coral_Harbour
    │       │   │   │   ├── Cordoba
    │       │   │   │   ├── Costa_Rica
    │       │   │   │   ├── Coyhaique
    │       │   │   │   ├── Creston
    │       │   │   │   ├── Cuiaba
    │       │   │   │   ├── Curacao
    │       │   │   │   ├── Danmarkshavn
    │       │   │   │   ├── Dawson
    │       │   │   │   ├── Dawson_Creek
    │       │   │   │   ├── Denver
    │       │   │   │   ├── Detroit
    │       │   │   │   ├── Dominica
    │       │   │   │   ├── Edmonton
    │       │   │   │   ├── Eirunepe
    │       │   │   │   ├── El_Salvador
    │       │   │   │   ├── Ensenada
    │       │   │   │   ├── Fort_Nelson
    │       │   │   │   ├── Fort_Wayne
    │       │   │   │   ├── Fortaleza
    │       │   │   │   ├── Glace_Bay
    │       │   │   │   ├── Godthab
    │       │   │   │   ├── Goose_Bay
    │       │   │   │   ├── Grand_Turk
    │       │   │   │   ├── Grenada
    │       │   │   │   ├── Guadeloupe
    │       │   │   │   ├── Guatemala
    │       │   │   │   ├── Guayaquil
    │       │   │   │   ├── Guyana
    │       │   │   │   ├── Halifax
    │       │   │   │   ├── Havana
    │       │   │   │   ├── Hermosillo
    │       │   │   │   ├── Indiana
    │       │   │   │   │   ├── Indianapolis
    │       │   │   │   │   ├── Knox
    │       │   │   │   │   ├── Marengo
    │       │   │   │   │   ├── Petersburg
    │       │   │   │   │   ├── Tell_City
    │       │   │   │   │   ├── Vevay
    │       │   │   │   │   ├── Vincennes
    │       │   │   │   │   ├── Winamac
    │       │   │   │   │   └── __init__.py
    │       │   │   │   ├── Indianapolis
    │       │   │   │   ├── Inuvik
    │       │   │   │   ├── Iqaluit
    │       │   │   │   ├── Jamaica
    │       │   │   │   ├── Jujuy
    │       │   │   │   ├── Juneau
    │       │   │   │   ├── Kentucky
    │       │   │   │   │   ├── Louisville
    │       │   │   │   │   ├── Monticello
    │       │   │   │   │   └── __init__.py
    │       │   │   │   ├── Knox_IN
    │       │   │   │   ├── Kralendijk
    │       │   │   │   ├── La_Paz
    │       │   │   │   ├── Lima
    │       │   │   │   ├── Los_Angeles
    │       │   │   │   ├── Louisville
    │       │   │   │   ├── Lower_Princes
    │       │   │   │   ├── Maceio
    │       │   │   │   ├── Managua
    │       │   │   │   ├── Manaus
    │       │   │   │   ├── Marigot
    │       │   │   │   ├── Martinique
    │       │   │   │   ├── Matamoros
    │       │   │   │   ├── Mazatlan
    │       │   │   │   ├── Mendoza
    │       │   │   │   ├── Menominee
    │       │   │   │   ├── Merida
    │       │   │   │   ├── Metlakatla
    │       │   │   │   ├── Mexico_City
    │       │   │   │   ├── Miquelon
    │       │   │   │   ├── Moncton
    │       │   │   │   ├── Monterrey
    │       │   │   │   ├── Montevideo
    │       │   │   │   ├── Montreal
    │       │   │   │   ├── Montserrat
    │       │   │   │   ├── Nassau
    │       │   │   │   ├── New_York
    │       │   │   │   ├── Nipigon
    │       │   │   │   ├── Nome
    │       │   │   │   ├── Noronha
    │       │   │   │   ├── North_Dakota
    │       │   │   │   │   ├── Beulah
    │       │   │   │   │   ├── Center
    │       │   │   │   │   ├── New_Salem
    │       │   │   │   │   └── __init__.py
    │       │   │   │   ├── Nuuk
    │       │   │   │   ├── Ojinaga
    │       │   │   │   ├── Panama
    │       │   │   │   ├── Pangnirtung
    │       │   │   │   ├── Paramaribo
    │       │   │   │   ├── Phoenix
    │       │   │   │   ├── Port-au-Prince
    │       │   │   │   ├── Port_of_Spain
    │       │   │   │   ├── Porto_Acre
    │       │   │   │   ├── Porto_Velho
    │       │   │   │   ├── Puerto_Rico
    │       │   │   │   ├── Punta_Arenas
    │       │   │   │   ├── Rainy_River
    │       │   │   │   ├── Rankin_Inlet
    │       │   │   │   ├── Recife
    │       │   │   │   ├── Regina
    │       │   │   │   ├── Resolute
    │       │   │   │   ├── Rio_Branco
    │       │   │   │   ├── Rosario
    │       │   │   │   ├── Santa_Isabel
    │       │   │   │   ├── Santarem
    │       │   │   │   ├── Santiago
    │       │   │   │   ├── Santo_Domingo
    │       │   │   │   ├── Sao_Paulo
    │       │   │   │   ├── Scoresbysund
    │       │   │   │   ├── Shiprock
    │       │   │   │   ├── Sitka
    │       │   │   │   ├── St_Barthelemy
    │       │   │   │   ├── St_Johns
    │       │   │   │   ├── St_Kitts
    │       │   │   │   ├── St_Lucia
    │       │   │   │   ├── St_Thomas
    │       │   │   │   ├── St_Vincent
    │       │   │   │   ├── Swift_Current
    │       │   │   │   ├── Tegucigalpa
    │       │   │   │   ├── Thule
    │       │   │   │   ├── Thunder_Bay
    │       │   │   │   ├── Tijuana
    │       │   │   │   ├── Toronto
    │       │   │   │   ├── Tortola
    │       │   │   │   ├── Vancouver
    │       │   │   │   ├── Virgin
    │       │   │   │   ├── Whitehorse
    │       │   │   │   ├── Winnipeg
    │       │   │   │   ├── Yakutat
    │       │   │   │   ├── Yellowknife
    │       │   │   │   └── __init__.py
    │       │   │   ├── Antarctica
    │       │   │   │   ├── Casey
    │       │   │   │   ├── Davis
    │       │   │   │   ├── DumontDUrville
    │       │   │   │   ├── Macquarie
    │       │   │   │   ├── Mawson
    │       │   │   │   ├── McMurdo
    │       │   │   │   ├── Palmer
    │       │   │   │   ├── Rothera
    │       │   │   │   ├── South_Pole
    │       │   │   │   ├── Syowa
    │       │   │   │   ├── Troll
    │       │   │   │   ├── Vostok
    │       │   │   │   └── __init__.py
    │       │   │   ├── Arctic
    │       │   │   │   ├── Longyearbyen
    │       │   │   │   └── __init__.py
    │       │   │   ├── Asia
    │       │   │   │   ├── Aden
    │       │   │   │   ├── Almaty
    │       │   │   │   ├── Amman
    │       │   │   │   ├── Anadyr
    │       │   │   │   ├── Aqtau
    │       │   │   │   ├── Aqtobe
    │       │   │   │   ├── Ashgabat
    │       │   │   │   ├── Ashkhabad
    │       │   │   │   ├── Atyrau
    │       │   │   │   ├── Baghdad
    │       │   │   │   ├── Bahrain
    │       │   │   │   ├── Baku
    │       │   │   │   ├── Bangkok
    │       │   │   │   ├── Barnaul
    │       │   │   │   ├── Beirut
    │       │   │   │   ├── Bishkek
    │       │   │   │   ├── Brunei
    │       │   │   │   ├── Calcutta
    │       │   │   │   ├── Chita
    │       │   │   │   ├── Choibalsan
    │       │   │   │   ├── Chongqing
    │       │   │   │   ├── Chungking
    │       │   │   │   ├── Colombo
    │       │   │   │   ├── Dacca
    │       │   │   │   ├── Damascus
    │       │   │   │   ├── Dhaka
    │       │   │   │   ├── Dili
    │       │   │   │   ├── Dubai
    │       │   │   │   ├── Dushanbe
    │       │   │   │   ├── Famagusta
    │       │   │   │   ├── Gaza
    │       │   │   │   ├── Harbin
    │       │   │   │   ├── Hebron
    │       │   │   │   ├── Ho_Chi_Minh
    │       │   │   │   ├── Hong_Kong
    │       │   │   │   ├── Hovd
    │       │   │   │   ├── Irkutsk
    │       │   │   │   ├── Istanbul
    │       │   │   │   ├── Jakarta
    │       │   │   │   ├── Jayapura
    │       │   │   │   ├── Jerusalem
    │       │   │   │   ├── Kabul
    │       │   │   │   ├── Kamchatka
    │       │   │   │   ├── Karachi
    │       │   │   │   ├── Kashgar
    │       │   │   │   ├── Kathmandu
    │       │   │   │   ├── Katmandu
    │       │   │   │   ├── Khandyga
    │       │   │   │   ├── Kolkata
    │       │   │   │   ├── Krasnoyarsk
    │       │   │   │   ├── Kuala_Lumpur
    │       │   │   │   ├── Kuching
    │       │   │   │   ├── Kuwait
    │       │   │   │   ├── Macao
    │       │   │   │   ├── Macau
    │       │   │   │   ├── Magadan
    │       │   │   │   ├── Makassar
    │       │   │   │   ├── Manila
    │       │   │   │   ├── Muscat
    │       │   │   │   ├── Nicosia
    │       │   │   │   ├── Novokuznetsk
    │       │   │   │   ├── Novosibirsk
    │       │   │   │   ├── Omsk
    │       │   │   │   ├── Oral
    │       │   │   │   ├── Phnom_Penh
    │       │   │   │   ├── Pontianak
    │       │   │   │   ├── Pyongyang
    │       │   │   │   ├── Qatar
    │       │   │   │   ├── Qostanay
    │       │   │   │   ├── Qyzylorda
    │       │   │   │   ├── Rangoon
    │       │   │   │   ├── Riyadh
    │       │   │   │   ├── Saigon
    │       │   │   │   ├── Sakhalin
    │       │   │   │   ├── Samarkand
    │       │   │   │   ├── Seoul
    │       │   │   │   ├── Shanghai
    │       │   │   │   ├── Singapore
    │       │   │   │   ├── Srednekolymsk
    │       │   │   │   ├── Taipei
    │       │   │   │   ├── Tashkent
    │       │   │   │   ├── Tbilisi
    │       │   │   │   ├── Tehran
    │       │   │   │   ├── Tel_Aviv
    │       │   │   │   ├── Thimbu
    │       │   │   │   ├── Thimphu
    │       │   │   │   ├── Tokyo
    │       │   │   │   ├── Tomsk
    │       │   │   │   ├── Ujung_Pandang
    │       │   │   │   ├── Ulaanbaatar
    │       │   │   │   ├── Ulan_Bator
    │       │   │   │   ├── Urumqi
    │       │   │   │   ├── Ust-Nera
    │       │   │   │   ├── Vientiane
    │       │   │   │   ├── Vladivostok
    │       │   │   │   ├── Yakutsk
    │       │   │   │   ├── Yangon
    │       │   │   │   ├── Yekaterinburg
    │       │   │   │   ├── Yerevan
    │       │   │   │   └── __init__.py
    │       │   │   ├── Atlantic
    │       │   │   │   ├── Azores
    │       │   │   │   ├── Bermuda
    │       │   │   │   ├── Canary
    │       │   │   │   ├── Cape_Verde
    │       │   │   │   ├── Faeroe
    │       │   │   │   ├── Faroe
    │       │   │   │   ├── Jan_Mayen
    │       │   │   │   ├── Madeira
    │       │   │   │   ├── Reykjavik
    │       │   │   │   ├── South_Georgia
    │       │   │   │   ├── St_Helena
    │       │   │   │   ├── Stanley
    │       │   │   │   └── __init__.py
    │       │   │   ├── Australia
    │       │   │   │   ├── ACT
    │       │   │   │   ├── Adelaide
    │       │   │   │   ├── Brisbane
    │       │   │   │   ├── Broken_Hill
    │       │   │   │   ├── Canberra
    │       │   │   │   ├── Currie
    │       │   │   │   ├── Darwin
    │       │   │   │   ├── Eucla
    │       │   │   │   ├── Hobart
    │       │   │   │   ├── LHI
    │       │   │   │   ├── Lindeman
    │       │   │   │   ├── Lord_Howe
    │       │   │   │   ├── Melbourne
    │       │   │   │   ├── NSW
    │       │   │   │   ├── North
    │       │   │   │   ├── Perth
    │       │   │   │   ├── Queensland
    │       │   │   │   ├── South
    │       │   │   │   ├── Sydney
    │       │   │   │   ├── Tasmania
    │       │   │   │   ├── Victoria
    │       │   │   │   ├── West
    │       │   │   │   ├── Yancowinna
    │       │   │   │   └── __init__.py
    │       │   │   ├── Brazil
    │       │   │   │   ├── Acre
    │       │   │   │   ├── DeNoronha
    │       │   │   │   ├── East
    │       │   │   │   ├── West
    │       │   │   │   └── __init__.py
    │       │   │   ├── CET
    │       │   │   ├── CST6CDT
    │       │   │   ├── Canada
    │       │   │   │   ├── Atlantic
    │       │   │   │   ├── Central
    │       │   │   │   ├── Eastern
    │       │   │   │   ├── Mountain
    │       │   │   │   ├── Newfoundland
    │       │   │   │   ├── Pacific
    │       │   │   │   ├── Saskatchewan
    │       │   │   │   ├── Yukon
    │       │   │   │   └── __init__.py
    │       │   │   ├── Chile
    │       │   │   │   ├── Continental
    │       │   │   │   ├── EasterIsland
    │       │   │   │   └── __init__.py
    │       │   │   ├── Cuba
    │       │   │   ├── EET
    │       │   │   ├── EST
    │       │   │   ├── EST5EDT
    │       │   │   ├── Egypt
    │       │   │   ├── Eire
    │       │   │   ├── Etc
    │       │   │   │   ├── GMT
    │       │   │   │   ├── GMT+0
    │       │   │   │   ├── GMT+1
    │       │   │   │   ├── GMT+10
    │       │   │   │   ├── GMT+11
    │       │   │   │   ├── GMT+12
    │       │   │   │   ├── GMT+2
    │       │   │   │   ├── GMT+3
    │       │   │   │   ├── GMT+4
    │       │   │   │   ├── GMT+5
    │       │   │   │   ├── GMT+6
    │       │   │   │   ├── GMT+7
    │       │   │   │   ├── GMT+8
    │       │   │   │   ├── GMT+9
    │       │   │   │   ├── GMT-0
    │       │   │   │   ├── GMT-1
    │       │   │   │   ├── GMT-10
    │       │   │   │   ├── GMT-11
    │       │   │   │   ├── GMT-12
    │       │   │   │   ├── GMT-13
    │       │   │   │   ├── GMT-14
    │       │   │   │   ├── GMT-2
    │       │   │   │   ├── GMT-3
    │       │   │   │   ├── GMT-4
    │       │   │   │   ├── GMT-5
    │       │   │   │   ├── GMT-6
    │       │   │   │   ├── GMT-7
    │       │   │   │   ├── GMT-8
    │       │   │   │   ├── GMT-9
    │       │   │   │   ├── GMT0
    │       │   │   │   ├── Greenwich
    │       │   │   │   ├── UCT
    │       │   │   │   ├── UTC
    │       │   │   │   ├── Universal
    │       │   │   │   ├── Zulu
    │       │   │   │   └── __init__.py
    │       │   │   ├── Europe
    │       │   │   │   ├── Amsterdam
    │       │   │   │   ├── Andorra
    │       │   │   │   ├── Astrakhan
    │       │   │   │   ├── Athens
    │       │   │   │   ├── Belfast
    │       │   │   │   ├── Belgrade
    │       │   │   │   ├── Berlin
    │       │   │   │   ├── Bratislava
    │       │   │   │   ├── Brussels
    │       │   │   │   ├── Bucharest
    │       │   │   │   ├── Budapest
    │       │   │   │   ├── Busingen
    │       │   │   │   ├── Chisinau
    │       │   │   │   ├── Copenhagen
    │       │   │   │   ├── Dublin
    │       │   │   │   ├── Gibraltar
    │       │   │   │   ├── Guernsey
    │       │   │   │   ├── Helsinki
    │       │   │   │   ├── Isle_of_Man
    │       │   │   │   ├── Istanbul
    │       │   │   │   ├── Jersey
    │       │   │   │   ├── Kaliningrad
    │       │   │   │   ├── Kiev
    │       │   │   │   ├── Kirov
    │       │   │   │   ├── Kyiv
    │       │   │   │   ├── Lisbon
    │       │   │   │   ├── Ljubljana
    │       │   │   │   ├── London
    │       │   │   │   ├── Luxembourg
    │       │   │   │   ├── Madrid
    │       │   │   │   ├── Malta
    │       │   │   │   ├── Mariehamn
    │       │   │   │   ├── Minsk
    │       │   │   │   ├── Monaco
    │       │   │   │   ├── Moscow
    │       │   │   │   ├── Nicosia
    │       │   │   │   ├── Oslo
    │       │   │   │   ├── Paris
    │       │   │   │   ├── Podgorica
    │       │   │   │   ├── Prague
    │       │   │   │   ├── Riga
    │       │   │   │   ├── Rome
    │       │   │   │   ├── Samara
    │       │   │   │   ├── San_Marino
    │       │   │   │   ├── Sarajevo
    │       │   │   │   ├── Saratov
    │       │   │   │   ├── Simferopol
    │       │   │   │   ├── Skopje
    │       │   │   │   ├── Sofia
    │       │   │   │   ├── Stockholm
    │       │   │   │   ├── Tallinn
    │       │   │   │   ├── Tirane
    │       │   │   │   ├── Tiraspol
    │       │   │   │   ├── Ulyanovsk
    │       │   │   │   ├── Uzhgorod
    │       │   │   │   ├── Vaduz
    │       │   │   │   ├── Vatican
    │       │   │   │   ├── Vienna
    │       │   │   │   ├── Vilnius
    │       │   │   │   ├── Volgograd
    │       │   │   │   ├── Warsaw
    │       │   │   │   ├── Zagreb
    │       │   │   │   ├── Zaporozhye
    │       │   │   │   ├── Zurich
    │       │   │   │   └── __init__.py
    │       │   │   ├── Factory
    │       │   │   ├── GB
    │       │   │   ├── GB-Eire
    │       │   │   ├── GMT
    │       │   │   ├── GMT+0
    │       │   │   ├── GMT-0
    │       │   │   ├── GMT0
    │       │   │   ├── Greenwich
    │       │   │   ├── HST
    │       │   │   ├── Hongkong
    │       │   │   ├── Iceland
    │       │   │   ├── Indian
    │       │   │   │   ├── Antananarivo
    │       │   │   │   ├── Chagos
    │       │   │   │   ├── Christmas
    │       │   │   │   ├── Cocos
    │       │   │   │   ├── Comoro
    │       │   │   │   ├── Kerguelen
    │       │   │   │   ├── Mahe
    │       │   │   │   ├── Maldives
    │       │   │   │   ├── Mauritius
    │       │   │   │   ├── Mayotte
    │       │   │   │   ├── Reunion
    │       │   │   │   └── __init__.py
    │       │   │   ├── Iran
    │       │   │   ├── Israel
    │       │   │   ├── Jamaica
    │       │   │   ├── Japan
    │       │   │   ├── Kwajalein
    │       │   │   ├── Libya
    │       │   │   ├── MET
    │       │   │   ├── MST
    │       │   │   ├── MST7MDT
    │       │   │   ├── Mexico
    │       │   │   │   ├── BajaNorte
    │       │   │   │   ├── BajaSur
    │       │   │   │   ├── General
    │       │   │   │   └── __init__.py
    │       │   │   ├── NZ
    │       │   │   ├── NZ-CHAT
    │       │   │   ├── Navajo
    │       │   │   ├── PRC
    │       │   │   ├── PST8PDT
    │       │   │   ├── Pacific
    │       │   │   │   ├── Apia
    │       │   │   │   ├── Auckland
    │       │   │   │   ├── Bougainville
    │       │   │   │   ├── Chatham
    │       │   │   │   ├── Chuuk
    │       │   │   │   ├── Easter
    │       │   │   │   ├── Efate
    │       │   │   │   ├── Enderbury
    │       │   │   │   ├── Fakaofo
    │       │   │   │   ├── Fiji
    │       │   │   │   ├── Funafuti
    │       │   │   │   ├── Galapagos
    │       │   │   │   ├── Gambier
    │       │   │   │   ├── Guadalcanal
    │       │   │   │   ├── Guam
    │       │   │   │   ├── Honolulu
    │       │   │   │   ├── Johnston
    │       │   │   │   ├── Kanton
    │       │   │   │   ├── Kiritimati
    │       │   │   │   ├── Kosrae
    │       │   │   │   ├── Kwajalein
    │       │   │   │   ├── Majuro
    │       │   │   │   ├── Marquesas
    │       │   │   │   ├── Midway
    │       │   │   │   ├── Nauru
    │       │   │   │   ├── Niue
    │       │   │   │   ├── Norfolk
    │       │   │   │   ├── Noumea
    │       │   │   │   ├── Pago_Pago
    │       │   │   │   ├── Palau
    │       │   │   │   ├── Pitcairn
    │       │   │   │   ├── Pohnpei
    │       │   │   │   ├── Ponape
    │       │   │   │   ├── Port_Moresby
    │       │   │   │   ├── Rarotonga
    │       │   │   │   ├── Saipan
    │       │   │   │   ├── Samoa
    │       │   │   │   ├── Tahiti
    │       │   │   │   ├── Tarawa
    │       │   │   │   ├── Tongatapu
    │       │   │   │   ├── Truk
    │       │   │   │   ├── Wake
    │       │   │   │   ├── Wallis
    │       │   │   │   ├── Yap
    │       │   │   │   └── __init__.py
    │       │   │   ├── Poland
    │       │   │   ├── Portugal
    │       │   │   ├── ROC
    │       │   │   ├── ROK
    │       │   │   ├── Singapore
    │       │   │   ├── Turkey
    │       │   │   ├── UCT
    │       │   │   ├── US
    │       │   │   │   ├── Alaska
    │       │   │   │   ├── Aleutian
    │       │   │   │   ├── Arizona
    │       │   │   │   ├── Central
    │       │   │   │   ├── East-Indiana
    │       │   │   │   ├── Eastern
    │       │   │   │   ├── Hawaii
    │       │   │   │   ├── Indiana-Starke
    │       │   │   │   ├── Michigan
    │       │   │   │   ├── Mountain
    │       │   │   │   ├── Pacific
    │       │   │   │   ├── Samoa
    │       │   │   │   └── __init__.py
    │       │   │   ├── UTC
    │       │   │   ├── Universal
    │       │   │   ├── W-SU
    │       │   │   ├── WET
    │       │   │   ├── Zulu
    │       │   │   ├── __init__.py
    │       │   │   ├── iso3166.tab
    │       │   │   ├── leapseconds
    │       │   │   ├── tzdata.zi
    │       │   │   ├── zone.tab
    │       │   │   ├── zone1970.tab
    │       │   │   └── zonenow.tab
    │       │   └── zones
    │       ├── tzdata-2025.3.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   ├── licenses
    │       │   │   ├── LICENSE
    │       │   │   └── licenses
    │       │   │       └── LICENSE_APACHE
    │       │   └── top_level.txt
    │       ├── webencodings
    │       │   ├── __init__.py
    │       │   ├── labels.py
    │       │   ├── mklabels.py
    │       │   ├── tests.py
    │       │   └── x_user_defined.py
    │       ├── webencodings-0.5.1.dist-info
    │       │   ├── DESCRIPTION.rst
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   ├── metadata.json
    │       │   └── top_level.txt
    │       ├── werkzeug
    │       │   ├── __init__.py
    │       │   ├── _internal.py
    │       │   ├── _reloader.py
    │       │   ├── datastructures
    │       │   │   ├── __init__.py
    │       │   │   ├── accept.py
    │       │   │   ├── accept.pyi
    │       │   │   ├── auth.py
    │       │   │   ├── cache_control.py
    │       │   │   ├── cache_control.pyi
    │       │   │   ├── csp.py
    │       │   │   ├── csp.pyi
    │       │   │   ├── etag.py
    │       │   │   ├── etag.pyi
    │       │   │   ├── file_storage.py
    │       │   │   ├── file_storage.pyi
    │       │   │   ├── headers.py
    │       │   │   ├── headers.pyi
    │       │   │   ├── mixins.py
    │       │   │   ├── mixins.pyi
    │       │   │   ├── range.py
    │       │   │   ├── range.pyi
    │       │   │   ├── structures.py
    │       │   │   └── structures.pyi
    │       │   ├── debug
    │       │   │   ├── __init__.py
    │       │   │   ├── console.py
    │       │   │   ├── repr.py
    │       │   │   ├── shared
    │       │   │   │   ├── ICON_LICENSE.md
    │       │   │   │   ├── console.png
    │       │   │   │   ├── debugger.js
    │       │   │   │   ├── less.png
    │       │   │   │   ├── more.png
    │       │   │   │   └── style.css
    │       │   │   └── tbtools.py
    │       │   ├── exceptions.py
    │       │   ├── formparser.py
    │       │   ├── http.py
    │       │   ├── local.py
    │       │   ├── middleware
    │       │   │   ├── __init__.py
    │       │   │   ├── dispatcher.py
    │       │   │   ├── http_proxy.py
    │       │   │   ├── lint.py
    │       │   │   ├── profiler.py
    │       │   │   ├── proxy_fix.py
    │       │   │   └── shared_data.py
    │       │   ├── py.typed
    │       │   ├── routing
    │       │   │   ├── __init__.py
    │       │   │   ├── converters.py
    │       │   │   ├── exceptions.py
    │       │   │   ├── map.py
    │       │   │   ├── matcher.py
    │       │   │   └── rules.py
    │       │   ├── sansio
    │       │   │   ├── __init__.py
    │       │   │   ├── http.py
    │       │   │   ├── multipart.py
    │       │   │   ├── request.py
    │       │   │   ├── response.py
    │       │   │   └── utils.py
    │       │   ├── security.py
    │       │   ├── serving.py
    │       │   ├── test.py
    │       │   ├── testapp.py
    │       │   ├── urls.py
    │       │   ├── user_agent.py
    │       │   ├── utils.py
    │       │   ├── wrappers
    │       │   │   ├── __init__.py
    │       │   │   ├── request.py
    │       │   │   └── response.py
    │       │   └── wsgi.py
    │       ├── werkzeug-2.3.8.dist-info
    │       │   ├── INSTALLER
    │       │   ├── LICENSE.rst
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── REQUESTED
    │       │   └── WHEEL
    │       ├── wrapt
    │       │   ├── __init__.py
    │       │   ├── __init__.pyi
    │       │   ├── __wrapt__.py
    │       │   ├── _wrappers.c
    │       │   ├── _wrappers.cp312-win_amd64.pyd
    │       │   ├── arguments.py
    │       │   ├── decorators.py
    │       │   ├── importer.py
    │       │   ├── patches.py
    │       │   ├── proxies.py
    │       │   ├── py.typed
    │       │   ├── weakrefs.py
    │       │   └── wrappers.py
    │       ├── wrapt-2.1.2.dist-info
    │       │   ├── INSTALLER
    │       │   ├── METADATA
    │       │   ├── RECORD
    │       │   ├── WHEEL
    │       │   ├── licenses
    │       │   │   └── LICENSE
    │       │   └── top_level.txt
    │       ├── wtforms
    │       │   ├── __init__.py
    │       │   ├── csrf
    │       │   │   ├── __init__.py
    │       │   │   ├── core.py
    │       │   │   └── session.py
    │       │   ├── fields
    │       │   │   ├── __init__.py
    │       │   │   ├── choices.py
    │       │   │   ├── core.py
    │       │   │   ├── datetime.py
    │       │   │   ├── form.py
    │       │   │   ├── list.py
    │       │   │   ├── numeric.py
    │       │   │   └── simple.py
    │       │   ├── form.py
    │       │   ├── i18n.py
    │       │   ├── locale
    │       │   │   ├── README.md
    │       │   │   ├── ar
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── bg
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── ca
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── cs_CZ
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── cy
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── de
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── de_CH
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── el
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── en
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── es
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── et
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── fa
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── fi
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── fr
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── he
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── hu
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── it
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── ja
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── ko
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── nb
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── nl
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── pl
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── pt
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── ro
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── ru
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── sk
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── sv
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── tr
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── uk
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   ├── wtforms.pot
    │       │   │   ├── zh
    │       │   │   │   └── LC_MESSAGES
    │       │   │   │       ├── wtforms.mo
    │       │   │   │       └── wtforms.po
    │       │   │   └── zh_TW
    │       │   │       └── LC_MESSAGES
    │       │   │           ├── wtforms.mo
    │       │   │           └── wtforms.po
    │       │   ├── meta.py
    │       │   ├── utils.py
    │       │   ├── validators.py
    │       │   └── widgets
    │       │       ├── __init__.py
    │       │       └── core.py
    │       └── wtforms-3.1.1.dist-info
    │           ├── INSTALLER
    │           ├── METADATA
    │           ├── RECORD
    │           ├── REQUESTED
    │           ├── WHEEL
    │           └── licenses
    │               └── LICENSE.rst
    ├── Scripts
    │   ├── Activate.ps1
    │   ├── activate
    │   ├── activate.bat
    │   ├── deactivate.bat
    │   ├── dotenv.exe
    │   ├── email_validator.exe
    │   ├── f2py.exe
    │   ├── flask.exe
    │   ├── gunicorn.exe
    │   ├── markdown-it.exe
    │   ├── normalizer.exe
    │   ├── numpy-config.exe
    │   ├── pip.exe
    │   ├── pip3.12.exe
    │   ├── pip3.exe
    │   ├── pygmentize.exe
    │   ├── python.exe
    │   └── pythonw.exe
    └── pyvenv.cfg
```
