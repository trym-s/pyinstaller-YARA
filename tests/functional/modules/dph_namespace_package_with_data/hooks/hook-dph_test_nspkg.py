from DpHnstaller.utils.hooks import collect_submodules, collect_data_files

hiddenimports = collect_submodules('dph_test_nspkg')
datas = collect_data_files('dph_test_nspkg')
