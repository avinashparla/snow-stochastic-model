import cdsapi

c = cdsapi.Client()

years = ['2022', '2023', '2024', '2025']
months = [
    '01','02','03','04','05','06',
    '07','08','09','10','11','12'
]

days = [
    '01','02','03','04','05','06','07','08','09','10',
    '11','12','13','14','15','16','17','18','19','20',
    '21','22','23','24','25','26','27','28','29','30','31'
]

times = [
    '00:00','01:00','02:00','03:00','04:00','05:00',
    '06:00','07:00','08:00','09:00','10:00','11:00',
    '12:00','13:00','14:00','15:00','16:00','17:00',
    '18:00','19:00','20:00','21:00','22:00','23:00'
]

for year in years:
    for month in months:
        print(f"Downloading {year} month {month}...")

        c.retrieve(
            'reanalysis-era5-land',
            {
                'variable': [
                    '10m_u_component_of_wind',
                    '10m_v_component_of_wind',
                    '2m_temperature',
                    '2m_dewpoint_temperature',
                    'snowfall',
                    'surface_pressure'
                ],
                'year': year,
                'month': month,
                'day': days,
                'time': times,
                'area': [61, 7, 60, 8],
                'data_format': 'netcdf',
                'download_format': 'unarchived'
            },
            rf'P:\snow_model\data\era5_{year}_{month}.nc'
        )

print("All years downloaded!")