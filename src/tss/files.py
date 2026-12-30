"""The government files this project reads, and the columns it keeps.

Names, street addresses, phone numbers, email addresses and license plates are
never downloaded. Company numbers and VINs are, because records can't be joined
or trucks counted without them. They stay in data/, which git ignores.
"""

BASE = "https://data.transportation.gov/resource/{id}.csv"

PASS_PROPERTY = """
dot_number insp_total driver_insp_total driver_oos_insp_total vehicle_insp_total
vehicle_oos_insp_total unsafe_driv_insp_w_viol unsafe_driv_measure unsafe_driv_ac
hos_driv_insp_w_viol hos_driv_measure hos_driv_ac driv_fit_insp_w_viol
driv_fit_measure driv_fit_ac contr_subst_insp_w_viol contr_subst_measure
contr_subst_ac veh_maint_insp_w_viol veh_maint_measure veh_maint_ac
"""

PASSENGER = " ".join(
    ["dot_number insp_total driver_insp_total driver_oos_insp_total",
     "vehicle_insp_total vehicle_oos_insp_total"]
    + [f"{c}_insp_w_viol {c}_measure {c}_pct {c}_rd_alert {c}_ac {c}_basic_alert"
       for c in ("unsafe_driv", "hos_driv", "driv_fit", "contr_subst", "veh_maint")])

FILES = {
    # Rows drop off the front of this one every day, so it goes first.
    "inspections": ("fx4q-ay7w", """
        change_date inspection_id dot_number report_state report_number insp_date
        insp_start_time insp_end_time registration_date region ci_status_code
        county_code_state county_code insp_level_id service_center census_source_id
        insp_facility cargo_tank hazmat_placard_req alcohol_control_sub
        drug_intrdctn_search size_weight_enf traffic_enf local_enf_jurisdiction
        pen_cen_match final_status_date post_acc_ind gross_comb_veh_wt viol_total
        oos_total driver_viol_total driver_oos_total vehicle_viol_total
        vehicle_oos_total hazmat_viol_total hazmat_oos_total snet_sequence_id
        transaction_code transaction_date upload_date upload_dot_number
        upload_search_indicator census_search_date snet_input_date source_office
        mcmis_add_date insp_carrier_state insp_interstate
        """),
    "violations": ("876r-jsdb", """
        change_date inspection_id insp_violation_id seq_no part_no part_no_section
        insp_viol_unit insp_unit_id insp_violation_category_id
        out_of_service_indicator defect_verification_id citation_number viol_code
        """),
    # What a court did with a ticket. The score drops the ones that were dismissed.
    "citations": ("qbt8-7vic", """
        change_date inspection_id vioseqnum adjseq citation_code citation_result
        """),
    "units": ("wt8s-2hbx", """
        change_date inspection_id insp_unit_id insp_unit_type_id insp_unit_number
        insp_unit_make insp_unit_license_state insp_unit_vehicle_id_number
        insp_unit_decal
        """),
    "crashes": ("aayw-vxb3", """
        change_date crash_id report_state report_number report_date report_time
        report_seq_no dot_number ci_status_code final_status_date state county_code
        truck_bus_ind trafficway_id access_control_id road_surface_condition_id
        cargo_body_type_id gvw_rating_id vehicle_identification_number
        vehicle_hazmat_placard weather_condition_id vehicle_configuration_id
        light_condition_id hazmat_released vehicles_in_accident fatalities injuries
        tow_away federal_recordable state_recordable snet_sequence_id
        transaction_code transaction_date upload_dot_number upload_search_indicator
        upload_date add_date crash_carrier_id crash_carrier_state
        crash_carrier_interstate no_id_flag crash_event_seq_id_desc
        """),
    "companies": ("az4n-8mr2", """
        mcs150_date add_date status_code dot_number carrier_operation
        business_org_id mcs150_mileage mcs150_mileage_year mcs151_mileage total_cars
        mcs150_update_code_id prior_revoke_flag business_org_desc truck_units
        power_units bus_units fleetsize recordable_crash_rate
        phy_nationality_indicator carship docket1prefix docket2prefix docket3prefix
        docket1_status_code docket2_status_code docket3_status_code pointnum
        total_intrastate_drivers mcsipstep mcsipdate hm_ind
        interstate_beyond_100_miles interstate_within_100_miles
        intrastate_beyond_100_miles intrastate_within_100_miles total_cdl
        total_drivers avg_drivers_leased_per_month classdef phy_country phy_state
        driver_inter_total review_type review_date safety_rating safety_rating_date
        crgo_genfreight crgo_household crgo_metalsheet crgo_motoveh crgo_drivetow
        crgo_logpole crgo_bldgmat crgo_mobilehome crgo_machlrg crgo_produce
        crgo_liqgas crgo_intermodal crgo_passengers crgo_oilfield crgo_livestock
        crgo_grainfeed crgo_coalcoke crgo_meat crgo_garbage crgo_usmail crgo_chem
        crgo_drybulk crgo_coldfood crgo_beverages crgo_paperprod crgo_utility
        crgo_farmsupp crgo_construct crgo_waterwell crgo_cargoothr
        owntruck owntract owntrail owncoach ownschool_1_8 ownschool_9_15 ownschool_16
        ownbus_16 ownvan_1_8 ownvan_9_15 ownlimo_1_8 ownlimo_9_15 ownlimo_16
        trmtruck trmtract trmtrail trmcoach trmschool_1_8 trmschool_9_15 trmschool_16
        trmbus_16 trmvan_1_8 trmvan_9_15 trmlimo_1_8 trmlimo_9_15 trmlimo_16
        trptruck trptract trptrail trpcoach trpschool_1_8 trpschool_9_15 trpschool_16
        trpbus_16 trpvan_1_8 trpvan_9_15 trplimo_1_8 trplimo_9_15 trplimo_16
        """),
    "sms_violations": ("8mt8-2mdr", """
        unique_id insp_date dot_number viol_code basic_desc oos_indicator oos_weight
        severity_weight time_weight total_severity_wght section_desc group_desc
        viol_unit
        """),
    "sms_inspections": ("rbkj-cgst", """
        unique_id report_number report_state dot_number insp_date insp_level_id
        county_code_state time_weight driver_oos_total vehicle_oos_total
        total_hazmat_sent oos_total hazmat_oos_total hazmat_placard_req
        unit_type_desc vin unit_type_desc2 vin2 unsafe_insp fatigued_insp
        dr_fitness_insp subt_alcohol_insp vh_maint_insp hm_insp basic_viol
        unsafe_viol fatigued_viol dr_fitness_viol subt_alcohol_viol vh_maint_viol
        hm_viol
        """),
    "sms_crashes": ("4wxs-vbns", """
        report_number report_seq_no dot_number report_date report_state fatalities
        injuries tow_away hazmat_released vehicle_id_number severity_weight
        time_weight citation_issued_desc seq_num not_preventable
        """),
    "sms_companies": ("kjg3-diqy", """
        dot_number carrier_operation hm_flag pc_flag phy_state phy_country
        mcs150_date mcs150_mileage mcs150_mileage_year add_date oic_state
        nbr_power_unit driver_total recent_mileage recent_mileage_year vmt_source_id
        private_only authorized_for_hire exempt_for_hire private_property
        private_passenger_business private_passenger_nonbusiness migrant us_mail
        federal_government state_government local_government indian_tribe
        """),
    "sms_answers_interstate": ("4y6x-dmck", PASS_PROPERTY),
    "sms_answers_intrastate": ("h9zy-gjn8", PASS_PROPERTY),
    # Bus companies. The 2015 law left their percentiles public, so these two also
    # check the ranking step.
    "sms_buses_interstate": ("m3ry-qcip", PASSENGER),
    "sms_buses_intrastate": ("h3zn-uid9", PASSENGER),
    "closing_orders": ("p2mt-9ige", "dot_number oos_date oos_reason status rescind_date"),
}

# The column whose first and last value goes in the manifest.
DATE_COLUMN = {
    "inspections": "insp_date", "crashes": "report_date", "companies": "add_date",
    "sms_violations": "insp_date", "sms_inspections": "insp_date",
    "sms_crashes": "report_date", "sms_companies": "add_date",
}

# Read as whole numbers. Everything else is kept exactly as published, as text.
WHOLE_NUMBERS = {
    "inspection_id", "insp_violation_id", "insp_unit_id", "crash_id", "unique_id",
    "insp_violation_category_id", "seq_no", "vioseqnum",
}


def columns(name):
    return FILES[name][1].split()


def dataset_id(name):
    return FILES[name][0]
