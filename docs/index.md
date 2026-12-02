# SDMx 2.0 Technical Specifications

SDMx Technical Standards Version 2.0 provide the technical specifications for the exchange of data and metadata based on a common information model. The scope of this work is to define formats for the exchange of aggregated statistical data and the metadata needed to understand how the data is structured. The major focus is on data presented as time series, although cross-sectional XML formats are also supported.

Version 2.0 Technical Standards are backward compatible with the earlier Version 1.0 work, which focused on XML- and EDIFACT-syntax data formats. Version 2.0 broadens the technical framework to support wider coverage of metadata exchange as well as a more detailed architecture for data and metadata exchange.

## Standards package

- **[Section 01 Framework](files/SDMx_2_0_SECTION_01_Framework.pdf)** (PDF). Introduces the documents in the Version 2.0 package and provides requirements for conformance.
- **[Section 02 Information Model: UML Conceptual Design](files/SDMx_2_0_SECTION_02_InformationModel.pdf)** (PDF). UML model and functional description, definition of classes, associations and attributes.
- **[Section 03A SDMx-ML](files/SDMx_2_0_SECTION_03A_SDMx_ML.pdf)** (PDF). Specifies and documents the XML formats for describing structure, data, metadata and interfaces to the registry.
- **[Section 03B SDMx-ML](files/SDMx_2_0_SECTION_03B_SDMx-ML_Schemas_and_Samples.zip)** (ZIP). A .ZIP file containing XML schemas and sample documents.
- **[Section 04 SDMx-EDI](files/SDMx_2_0_SECTION_04_SDMx-EDI.pdf)** (PDF). Specifies and documents the EDIFACT format for describing structure and data. Includes samples.
- **[Section 05 Registry Specification – Logical Interfaces](files/SDMx_2_0_SECTION_05_RegistrySpecification.pdf)** (PDF). Provides the specification for the logical registry interfaces, including subscription/notification, registration/submission of data and metadata, and querying.
- **[Section 06 Implementor’s Guide for SDMx Standards](files/SDMx_2_0_SECTION_06_ImplementorsGuide.pdf)** (PDF). Provides a high level explanation of the Information Model that will be useful for implementers, together with examples. Provides best practices and information for implementers wishing to work with both the XML and EDIFACT formats.
- **[Section 07 Web Services Guidelines](files/SDMx_2_0_SECTION_07_WebServicesGuidelines.pdf)** (PDF). Provides suggestions for the use of SDMx-ML formats in web services.
- **[.ZIP File of all the SDMx Standards (Version 2.0)](files/SDMx_2_0_AllSections.zip)** (ZIP). ZIP file of all the above documents.

## Comment and disposition logs

Public and Project Team disposition logs relating to inputs on the earlier Version 2.0 draft documents.

- **[Disposition Log of Public Comments](files/SDMx_2_0_DispositionLog_Public.pdf)** (PDF). A table of public input and dispositions.
- **[Disposition Log of Project Team Comments](files/SDMx_2_0_DispositionLog_ProjectTeam.pdf)** (PDF). A table of project team input and dispositions.

## Developer links

Downloads for developers working with the Version 2.0 SDMx Standards. The individual schema and sample files below are taken from the Section 03B ZIP file and should be kept in a single directory, as the schemas reference each other by relative file name.

### ZIP files

- **[ZIP File of All Schemas, Sample Files, and Documentation](files/SDMx_2_0_SECTION_03A_Documentation_and_SECTION_03B_SDMx-ML_Schemas_and_Samples.zip)** (ZIP). This includes Section 03A SDMx-ML along with all of the schemas and sample.
- **[ZIP File of All Schemas and Samples](files/SDMx_2_0_SECTION_03B_SDMx-ML_Schemas_and_Samples.zip)** (ZIP). This includes all of the schemas and samples for SDMx-ML.
- **[ReadMe.txt](files/sdmx-ml/ReadMe.txt)** (TXT). Explains which files are general-purpose schemas and which are samples.

### Standard schemas

- **[SDMXMessage.xsd](files/sdmx-ml/SDMXMessage.xsd)** (XSD). This is the schema file used by all SDMx messages for describing the common header information.
- **[SDMXCommon.xsd](files/sdmx-ml/SDMXCommon.xsd)** (XSD). This is the schema file providing some common type definitions used in other SDMx-ML schemas.
- **[xml.xsd](files/sdmx-ml/xml.xsd)** (XSD). This schema is included for convenience, as it is required by the SDMXCommon.xsd schema. It provides for the use of the xml:lang attribute.
- **[SDMXStructure.xsd](files/sdmx-ml/SDMXStructure.xsd)** (XSD). This schema provides for SDMx-ML structural descriptions: agencies, codelists, concepts, metadata structure definitions, key families, structure sets, reporting taxonomies, hierarchical codelists, and processes.
- **[SDMXRegistry.xsd](files/sdmx-ml/SDMXRegistry.xsd)** (XSD). This schema provides for SDMx-ML registry interfaces for submitting, registering, and querying an SDMx registry, and for subscribing and notification of registry events.
- **[SDMXGenericData.xsd](files/sdmx-ml/SDMXGenericData.xsd)** (XSD). This schema provides a generic format for statistical data in a time-series presentation. It is not specific to the use of a specific key family.
- **[SDMXGenericMetadata.xsd](files/sdmx-ml/SDMXGenericMetadata.xsd)** (XSD). This schema provides a generic format for reference metadata. It is not specific to the use of a specific metadata structure definition.
- **[SDMXCompactData.xsd](files/sdmx-ml/SDMXCompactData.xsd)** (XSD). This is a base schema which is extended by users into key-family-specific schemas owned by their creator, which are optimized for marking up large amounts of time-series data. (See Section 03A SDMx-ML for standard mappings from a key family to a key-family-specific schema).
- **[SDMXUtilityData.xsd](files/sdmx-ml/SDMXUtilityData.xsd)** (XSD). This is a base schema which is extended by users into key-family-specific schemas owned by their creator, which are optimized for validation with a generic XML parser. (See Section 03A SDMx-ML for standard mappings from a key family to a key-family-specific schema).
- **[SDMXCrossSectionalData.xsd](files/sdmx-ml/SDMXCrossSectionalData.xsd)** (XSD). This is a base schema which is extended by users into key-family-specific schemas owned by their creator, which are optimized for marking up large amounts of cross-sectional data. (See Section 03A SDMx-ML for standard mappings from a key family to a key-family-specific schema).
- **[SDMXMetadataReport.xsd](files/sdmx-ml/SDMXMetadataReport.xsd)** (XSD). This is a base schema which is extended by users into metadata-structure-specific schemas owned by their creator. (See Section 03A SDMx-ML for standard mappings from a metadata structure definition to a metadata-structure-specific metadata report schema).
- **[SDMXQuery.xsd](files/sdmx-ml/SDMXQuery.xsd)** (XSD). This is a schema for creating queries for SDMx-ML structures or data files.

### Sample key-family-specific schemas

- **[BIS_JOINT_DEBT_Compact.xsd](files/sdmx-ml/BIS_JOINT_DEBT_Compact.xsd)** (XSD). This is a sample Compact Data key-family-specific schema which aligns with the key family described in StructureSample.xml.
- **[BIS_JOINT_DEBT_Utility.xsd](files/sdmx-ml/BIS_JOINT_DEBT_Utility.xsd)** (XSD). This is a sample Utility Data key-family-specific schema which aligns with the key family described in StructureSample.xml.
- **[BIS_JOINT_DEBT_CrossSectional.xsd](files/sdmx-ml/BIS_JOINT_DEBT_CrossSectional.xsd)** (XSD). This is a sample Cross-Sectional Data key-family-specific schema which aligns with the key family described in StructureSample.xml.

### Sample metadata-structure-specific schemas

- **[IMF_CONTACT_MetadataReport.xsd](files/sdmx-ml/IMF_CONTACT_MetadataReport.xsd)** (XSD). This is a sample metadata-structure-specific metadata report which aligns with the metadata structure definition in ContactMDStructureSample.xml.

### Sample XML data files

- **[StructureSample.xml](files/sdmx-ml/StructureSample.xml)** (XML). This is a sample key family in SDMx-ML format.
- **[GenericSample.xml](files/sdmx-ml/GenericSample.xml)** (XML). This is a sample of data marked up in the SDMx-ML Generic Data format. (It agrees with the key family in StructureSample.xml)
- **[CompactSample.xml](files/sdmx-ml/CompactSample.xml)** (XML). This is a sample of data marked up in the SDMx-ML Compact Data format. (It agrees with the key family in StructureSample.xml)
- **[UtilitySample.xml](files/sdmx-ml/UtilitySample.xml)** (XML). This is a sample of data marked up in the SDMx-ML Utility Data format. (It agrees with the key family in StructureSample.xml)
- **[CrossSectionalSample.xml](files/sdmx-ml/CrossSectionalSample.xml)** (XML). This is a sample of data marked up in the SDMx-ML Cross-Sectional Data format. (It agrees with the key family in StructureSample.xml)

### Sample XML query files

- **[QuerySample.xml](files/sdmx-ml/QuerySample.xml)** (XML). This is a sample of a query in SDMx-ML.

### Sample XML metadata files

- **[ContactMDStructureSample.xml](files/sdmx-ml/ContactMDStructureSample.xml)** (XML). This is a sample of a reference metadata structure definition in SDMx-ML.
- **[GenericMetadataSample.xml](files/sdmx-ml/GenericMetadataSample.xml)** (XML). This is a sample of a generic metadata instance in SDMx-ML, which agrees with the metadata structure definition in ContactMDStructureSample.xml.
- **[GenericMetadataSample2.xml](files/sdmx-ml/GenericMetadataSample2.xml)** (XML). This is another sample of a generic metadata instance in SDMx-ML, which agrees with the metadata structure definition in ContactMDStructureSample.xml.
- **[MetadataReportSample.xml](files/sdmx-ml/MetadataReportSample.xml)** (XML). This is a sample of a metadata-structure-specific metadata instance in SDMx-ML, which agrees with the metadata structure definition in ContactMDStructureSample.xml, and uses the generated schema IMF_CONTACT_MetadataReport.xsd.

### Sample XML registry interfaces files

- **[SubmitRegistrationRequest.xml](files/sdmx-ml/SubmitRegistrationRequest.xml)** (XML). This is an SDMx-ML instance showing a request document for the registration of a data set in an SDMx Registry.
- **[SubmitRegistrationResponse.xml](files/sdmx-ml/SubmitRegistrationResponse.xml)** (XML). This is an SDMx-ML instance showing the response to SubmitRegistrationRequest.xml.
- **[QueryRegistrationRequest.xml](files/sdmx-ml/QueryRegistrationRequest.xml)** (XML). This is an SDMx-ML instance showing a request document for querying the data sets registered in an SDMx Registry.
- **[QueryRegistrationResponse.xml](files/sdmx-ml/QueryRegistrationResponse.xml)** (XML). This is an SDMx-ML instance showing the response to QueryRegistrationRequest.xml.
- **[SubmitProvisioningRequest.xml](files/sdmx-ml/SubmitProvisioningRequest.xml)** (XML). This is an SDMx-ML instance showing a request document for the submission of provisioning metadata to an SDMx Registry.
- **[SubmitProvisioningResponse.xml](files/sdmx-ml/SubmitProvisioningResponse.xml)** (XML). This is an SDMx-ML instance showing the response to SubmitProvisioningRequest.xml.
- **[QueryProvisioningRequest.xml](files/sdmx-ml/QueryProvisioningRequest.xml)** (XML). This is an SDMx-ML instance showing a request document for querying the provisioning metadata in an SDMx Registry.
- **[QueryProvisioningResponse.xml](files/sdmx-ml/QueryProvisioningResponse.xml)** (XML). This is an SDMx-ML instance showing the response to QueryProvisioningRequest.xml.
- **[SubmitStructureRequest.xml](files/sdmx-ml/SubmitStructureRequest.xml)** (XML). This is an SDMx-ML instance showing a request document for the submission of structural metadata to an SDMx Registry.
- **[SubmitStructureResponse.xml](files/sdmx-ml/SubmitStructureResponse.xml)** (XML). This is an SDMx-ML instance showing the response to SubmitStructureRequest.xml.
- **[QueryStructureRequest.xml](files/sdmx-ml/QueryStructureRequest.xml)** (XML). This is an SDMx-ML instance showing a request document for querying the structural metadata in an SDMx Registry.
- **[QueryStructureResponse.xml](files/sdmx-ml/QueryStructureResponse.xml)** (XML). This is an SDMx-ML instance showing the response to QueryStructureRequest.xml.
- **[SubmitSubscriptionRequest.xml](files/sdmx-ml/SubmitSubscriptionRequest.xml)** (XML). This is an SDMx-ML instance showing a request document for subscribing to notification of change events in an SDMx Registry.
- **[SubmitSubscriptionResponse.xml](files/sdmx-ml/SubmitSubscriptionResponse.xml)** (XML). This is an SDMx-ML instance showing the response to SubmitSubscriptionRequest.xml.
- **[NotifyRegistryEvent.xml](files/sdmx-ml/NotifyRegistryEvent.xml)** (XML). This is an SDMx-ML instance showing a notification by the registry of a change event, in SDMx-ML.
