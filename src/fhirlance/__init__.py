"""High-performance FHIR R4, R4B, and R5 structural and multi-IG profile validator."""

from fhirlance.base import DomainResourceBase, FHIRBaseModel
from fhirlance.conceptmap import (
    ConceptMapRegistry,
    ConceptMapSpec,
    TranslateMatch,
    TranslateRequest,
    TranslateResult,
    parse_concept_map,
    translate_code,
)
from fhirlance.dataset import (
    NdjsonByteChunk,
    StreamRecordResult,
    compute_ndjson_byte_chunks,
    iter_ndjson_byte_chunks,
    loads_strict_json,
    stream_validate_dataset,
    validate_dataset,
)
from fhirlance.formatters import (
    STREAM_OUTPUT_FORMATS,
    SUPPORTED_OUTPUT_FORMATS,
    dataset_to_junit_xml,
    dataset_to_operation_outcome,
    dataset_to_sarif,
    format_dataset_report,
    format_stream_record,
    issues_to_operation_outcome,
    validate_to_operation_outcome,
)
from fhirlance.ig_loader import (
    clear_ig_cache,
    detect_ig_fhir_version,
    load_compiled_ig_extensions,
    load_compiled_ig_profiles,
    load_ig_concept_maps,
    load_raw_ig_extensions,
    load_raw_ig_profiles,
    register_ig,
    resolve_effective_fhir_version,
)
from fhirlance.profiles import EXTENSION_CONSTRAINTS, PROFILE_CONSTRAINTS
from fhirlance.resource_validator import validate_resource
from fhirlance.resources import RESOURCE_MODELS
from fhirlance.server import (
    FHIRLanceASGIApp,
    ServeBindOptions,
    ServerConfig,
    create_app,
    run_server,
)
from fhirlance.terminology import (
    TerminologyResult,
    TxClient,
    TxOptions,
    parse_tx_options,
    validate_binding_value,
    validate_remote_code,
    validate_standalone_codings,
)
from fhirlance.validator import validate_dataset_structural
from fhirlance.versions import (
    DEFAULT_FHIR_VERSION,
    SUPPORTED_FHIR_VERSIONS,
    FhirVersion,
    FhirVersionBundle,
    get_version_bundle,
    normalize_fhir_version,
)

__version__ = "1.0.0"

__all__ = [
    "DEFAULT_FHIR_VERSION",
    "EXTENSION_CONSTRAINTS",
    "PROFILE_CONSTRAINTS",
    "RESOURCE_MODELS",
    "STREAM_OUTPUT_FORMATS",
    "SUPPORTED_FHIR_VERSIONS",
    "SUPPORTED_OUTPUT_FORMATS",
    "ConceptMapRegistry",
    "ConceptMapSpec",
    "DomainResourceBase",
    "FHIRBaseModel",
    "FHIRLanceASGIApp",
    "FhirVersion",
    "FhirVersionBundle",
    "NdjsonByteChunk",
    "ServeBindOptions",
    "ServerConfig",
    "StreamRecordResult",
    "TerminologyResult",
    "TranslateMatch",
    "TranslateRequest",
    "TranslateResult",
    "TxClient",
    "TxOptions",
    "__version__",
    "clear_ig_cache",
    "compute_ndjson_byte_chunks",
    "create_app",
    "dataset_to_junit_xml",
    "dataset_to_operation_outcome",
    "dataset_to_sarif",
    "detect_ig_fhir_version",
    "format_dataset_report",
    "format_stream_record",
    "get_version_bundle",
    "issues_to_operation_outcome",
    "iter_ndjson_byte_chunks",
    "load_compiled_ig_extensions",
    "load_compiled_ig_profiles",
    "load_ig_concept_maps",
    "load_raw_ig_extensions",
    "load_raw_ig_profiles",
    "loads_strict_json",
    "normalize_fhir_version",
    "parse_concept_map",
    "parse_tx_options",
    "register_ig",
    "resolve_effective_fhir_version",
    "run_server",
    "stream_validate_dataset",
    "translate_code",
    "validate_binding_value",
    "validate_dataset",
    "validate_dataset_structural",
    "validate_remote_code",
    "validate_resource",
    "validate_standalone_codings",
    "validate_to_operation_outcome",
]
