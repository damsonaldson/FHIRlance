"""Generated FHIR R5 resource models (158 base resources)."""
from __future__ import annotations
from typing import Annotated, Any, Literal
from pydantic import Field, StrictBool, StrictStr, model_validator
from fhirlance.r5 import types as fhir_types
from fhirlance.base import (
    DomainResourceBase, FHIRBaseModel, FHIRCode, FHIRDate, FHIRDateTime, FHIRDecimal,
    FHIRId, FHIRInstant, FHIRInteger, FHIRInteger64, FHIRPositiveInt, FHIRString,
    FHIRTime, FHIRUnsignedInt,
)

class DomainResourceModel(DomainResourceBase):
    meta: fhir_types.Meta | None = None
    text: fhir_types.Narrative | None = None
    contained: Annotated[list[dict[str, Any]], Field(min_length=1)] | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None

class AccountCoverage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    coverage: fhir_types.Reference
    priority: FHIRPositiveInt | None = None
class AccountGuarantor(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    party: fhir_types.Reference
    onHold: StrictBool | None = None
    period: fhir_types.Period | None = None
class AccountDiagnosis(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt | None = None
    condition: fhir_types.CodeableReference
    dateOfDiagnosis: FHIRDateTime | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    onAdmission: StrictBool | None = None
    packageCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class AccountProcedure(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt | None = None
    code: fhir_types.CodeableReference
    dateOfService: FHIRDateTime | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    packageCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    device: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class AccountRelatedAccount(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    relationship: fhir_types.CodeableConcept | None = None
    account: fhir_types.Reference
class AccountBalance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    aggregate: fhir_types.CodeableConcept | None = None
    term: fhir_types.CodeableConcept | None = None
    estimate: StrictBool | None = None
    amount: fhir_types.Money
class Account(DomainResourceModel):
    resourceType: Literal['Account']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'entered-in-error', 'inactive', 'on-hold', 'unknown']
    billingStatus: fhir_types.CodeableConcept | None = None
    type: fhir_types.CodeableConcept | None = None
    name: FHIRString | None = None
    subject: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    servicePeriod: fhir_types.Period | None = None
    coverage: Annotated[list[AccountCoverage], Field(min_length=1)] | None = None
    owner: fhir_types.Reference | None = None
    description: StrictStr | None = None
    guarantor: Annotated[list[AccountGuarantor], Field(min_length=1)] | None = None
    diagnosis: Annotated[list[AccountDiagnosis], Field(min_length=1)] | None = None
    procedure: Annotated[list[AccountProcedure], Field(min_length=1)] | None = None
    relatedAccount: Annotated[list[AccountRelatedAccount], Field(min_length=1)] | None = None
    currency: fhir_types.CodeableConcept | None = None
    balance: Annotated[list[AccountBalance], Field(min_length=1)] | None = None
    calculatedAt: FHIRInstant | None = None

class ActivityDefinitionParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['careteam', 'device', 'group', 'healthcareservice', 'location', 'organization', 'patient', 'practitioner', 'practitionerrole', 'relatedperson'] | None = None
    typeCanonical: StrictStr | None = None
    typeReference: fhir_types.Reference | None = None
    role: fhir_types.CodeableConcept | None = None
    function: fhir_types.CodeableConcept | None = None
class ActivityDefinitionDynamicValue(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    path: FHIRString
    expression: fhir_types.Expression
class ActivityDefinition(DomainResourceModel):
    resourceType: Literal['ActivityDefinition']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    subtitle: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    subjectCodeableConcept: fhir_types.CodeableConcept | None = None
    subjectReference: fhir_types.Reference | None = None
    subjectCanonical: StrictStr | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    usage: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    topic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    library: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    kind: Literal['Appointment', 'AppointmentResponse', 'CarePlan', 'Claim', 'CommunicationRequest', 'CoverageEligibilityRequest', 'DeviceRequest', 'EnrollmentRequest', 'ImmunizationRecommendation', 'MedicationRequest', 'NutritionOrder', 'RequestOrchestration', 'ServiceRequest', 'SupplyRequest', 'Task', 'Transport', 'VisionPrescription'] | None = None
    profile: StrictStr | None = None
    code: fhir_types.CodeableConcept | None = None
    intent: Literal['directive', 'filler-order', 'instance-order', 'option', 'order', 'original-order', 'plan', 'proposal', 'reflex-order'] | None = None
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    doNotPerform: StrictBool | None = None
    timingTiming: fhir_types.Timing | None = None
    timingAge: fhir_types.Age | None = None
    timingRange: fhir_types.Range | None = None
    timingDuration: fhir_types.Duration | None = None
    asNeededBoolean: StrictBool | None = None
    asNeededCodeableConcept: fhir_types.CodeableConcept | None = None
    location: fhir_types.CodeableReference | None = None
    participant: Annotated[list[ActivityDefinitionParticipant], Field(min_length=1)] | None = None
    productReference: fhir_types.Reference | None = None
    productCodeableConcept: fhir_types.CodeableConcept | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    dosage: Annotated[list[fhir_types.Dosage], Field(min_length=1)] | None = None
    bodySite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    specimenRequirement: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    observationRequirement: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    observationResultRequirement: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    transform: StrictStr | None = None
    dynamicValue: Annotated[list[ActivityDefinitionDynamicValue], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ActivityDefinition':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        _present = sum(1 for _f in ('subjectCodeableConcept', 'subjectReference', 'subjectCanonical',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('subject[x] allows at most one value')
        _present = sum(1 for _f in ('timingTiming', 'timingAge', 'timingRange', 'timingDuration',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('timing[x] allows at most one value')
        _present = sum(1 for _f in ('asNeededBoolean', 'asNeededCodeableConcept',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('asNeeded[x] allows at most one value')
        _present = sum(1 for _f in ('productReference', 'productCodeableConcept',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('product[x] allows at most one value')
        return self

class ActorDefinition(DomainResourceModel):
    resourceType: Literal['ActorDefinition']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    type: Literal['person', 'system']
    documentation: StrictStr | None = None
    reference: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    capabilities: StrictStr | None = None
    derivedFrom: Annotated[list[StrictStr], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ActorDefinition':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class AdministrableProductDefinitionProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueDate: FHIRDate | None = None
    valueBoolean: StrictBool | None = None
    valueMarkdown: StrictStr | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueReference: fhir_types.Reference | None = None
    status: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'AdministrableProductDefinitionProperty':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueQuantity', 'valueDate', 'valueBoolean', 'valueMarkdown', 'valueAttachment', 'valueReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class AdministrableProductDefinitionRouteOfAdministrationTargetSpeciesWithdrawalPeriod(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    tissue: fhir_types.CodeableConcept
    value: fhir_types.Quantity
    supportingInformation: FHIRString | None = None
class AdministrableProductDefinitionRouteOfAdministrationTargetSpecies(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    withdrawalPeriod: Annotated[list[AdministrableProductDefinitionRouteOfAdministrationTargetSpeciesWithdrawalPeriod], Field(min_length=1)] | None = None
class AdministrableProductDefinitionRouteOfAdministration(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    firstDose: fhir_types.Quantity | None = None
    maxSingleDose: fhir_types.Quantity | None = None
    maxDosePerDay: fhir_types.Quantity | None = None
    maxDosePerTreatmentPeriod: fhir_types.Ratio | None = None
    maxTreatmentPeriod: fhir_types.Duration | None = None
    targetSpecies: Annotated[list[AdministrableProductDefinitionRouteOfAdministrationTargetSpecies], Field(min_length=1)] | None = None
class AdministrableProductDefinition(DomainResourceModel):
    resourceType: Literal['AdministrableProductDefinition']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    formOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    administrableDoseForm: fhir_types.CodeableConcept | None = None
    unitOfPresentation: fhir_types.CodeableConcept | None = None
    producedFrom: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    ingredient: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    device: fhir_types.Reference | None = None
    description: StrictStr | None = None
    property: Annotated[list[AdministrableProductDefinitionProperty], Field(min_length=1)] | None = None
    routeOfAdministration: Annotated[list[AdministrableProductDefinitionRouteOfAdministration], Field(min_length=1)]

class AdverseEventParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class AdverseEventSuspectEntityCausality(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    assessmentMethod: fhir_types.CodeableConcept | None = None
    entityRelatedness: fhir_types.CodeableConcept | None = None
    author: fhir_types.Reference | None = None
class AdverseEventSuspectEntity(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    instanceCodeableConcept: fhir_types.CodeableConcept | None = None
    instanceReference: fhir_types.Reference | None = None
    causality: AdverseEventSuspectEntityCausality | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'AdverseEventSuspectEntity':
        _present = sum(1 for _f in ('instanceCodeableConcept', 'instanceReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('instance[x] requires exactly one value')
        return self
class AdverseEventContributingFactor(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemReference: fhir_types.Reference | None = None
    itemCodeableConcept: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'AdverseEventContributingFactor':
        _present = sum(1 for _f in ('itemReference', 'itemCodeableConcept',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('item[x] requires exactly one value')
        return self
class AdverseEventPreventiveAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemReference: fhir_types.Reference | None = None
    itemCodeableConcept: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'AdverseEventPreventiveAction':
        _present = sum(1 for _f in ('itemReference', 'itemCodeableConcept',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('item[x] requires exactly one value')
        return self
class AdverseEventMitigatingAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemReference: fhir_types.Reference | None = None
    itemCodeableConcept: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'AdverseEventMitigatingAction':
        _present = sum(1 for _f in ('itemReference', 'itemCodeableConcept',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('item[x] requires exactly one value')
        return self
class AdverseEventSupportingInfo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemReference: fhir_types.Reference | None = None
    itemCodeableConcept: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'AdverseEventSupportingInfo':
        _present = sum(1 for _f in ('itemReference', 'itemCodeableConcept',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('item[x] requires exactly one value')
        return self
class AdverseEvent(DomainResourceModel):
    resourceType: Literal['AdverseEvent']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['completed', 'entered-in-error', 'in-progress', 'unknown']
    actuality: Literal['actual', 'potential']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrencePeriod: fhir_types.Period | None = None
    occurrenceTiming: fhir_types.Timing | None = None
    detected: FHIRDateTime | None = None
    recordedDate: FHIRDateTime | None = None
    resultingEffect: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    seriousness: fhir_types.CodeableConcept | None = None
    outcome: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    recorder: fhir_types.Reference | None = None
    participant: Annotated[list[AdverseEventParticipant], Field(min_length=1)] | None = None
    study: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    expectedInResearchStudy: StrictBool | None = None
    suspectEntity: Annotated[list[AdverseEventSuspectEntity], Field(min_length=1)] | None = None
    contributingFactor: Annotated[list[AdverseEventContributingFactor], Field(min_length=1)] | None = None
    preventiveAction: Annotated[list[AdverseEventPreventiveAction], Field(min_length=1)] | None = None
    mitigatingAction: Annotated[list[AdverseEventMitigatingAction], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[AdverseEventSupportingInfo], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'AdverseEvent':
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrencePeriod', 'occurrenceTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurrence[x] allows at most one value')
        return self

class AllergyIntoleranceParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class AllergyIntoleranceReaction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    substance: fhir_types.CodeableConcept | None = None
    manifestation: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)]
    description: FHIRString | None = None
    onset: FHIRDateTime | None = None
    severity: Literal['mild', 'moderate', 'severe'] | None = None
    exposureRoute: fhir_types.CodeableConcept | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
class AllergyIntolerance(DomainResourceModel):
    resourceType: Literal['AllergyIntolerance']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    clinicalStatus: fhir_types.CodeableConcept | None = None
    verificationStatus: fhir_types.CodeableConcept | None = None
    type: fhir_types.CodeableConcept | None = None
    category: Annotated[list[Literal['biologic', 'environment', 'food', 'medication']], Field(min_length=1)] | None = None
    criticality: Literal['high', 'low', 'unable-to-assess'] | None = None
    code: fhir_types.CodeableConcept | None = None
    patient: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    onsetDateTime: FHIRDateTime | None = None
    onsetAge: fhir_types.Age | None = None
    onsetPeriod: fhir_types.Period | None = None
    onsetRange: fhir_types.Range | None = None
    onsetString: FHIRString | None = None
    recordedDate: FHIRDateTime | None = None
    participant: Annotated[list[AllergyIntoleranceParticipant], Field(min_length=1)] | None = None
    lastOccurrence: FHIRDateTime | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    reaction: Annotated[list[AllergyIntoleranceReaction], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'AllergyIntolerance':
        _present = sum(1 for _f in ('onsetDateTime', 'onsetAge', 'onsetPeriod', 'onsetRange', 'onsetString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('onset[x] allows at most one value')
        return self

class AppointmentParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
    actor: fhir_types.Reference | None = None
    required: StrictBool | None = None
    status: Literal['accepted', 'declined', 'needs-action', 'tentative']
class AppointmentRecurrenceTemplateWeeklyTemplate(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    monday: StrictBool | None = None
    tuesday: StrictBool | None = None
    wednesday: StrictBool | None = None
    thursday: StrictBool | None = None
    friday: StrictBool | None = None
    saturday: StrictBool | None = None
    sunday: StrictBool | None = None
    weekInterval: FHIRPositiveInt | None = None
class AppointmentRecurrenceTemplateMonthlyTemplate(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    dayOfMonth: FHIRPositiveInt | None = None
    nthWeekOfMonth: fhir_types.Coding | None = None
    dayOfWeek: fhir_types.Coding | None = None
    monthInterval: FHIRPositiveInt
class AppointmentRecurrenceTemplateYearlyTemplate(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    yearInterval: FHIRPositiveInt
class AppointmentRecurrenceTemplate(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    timezone: fhir_types.CodeableConcept | None = None
    recurrenceType: fhir_types.CodeableConcept
    lastOccurrenceDate: FHIRDate | None = None
    occurrenceCount: FHIRPositiveInt | None = None
    occurrenceDate: Annotated[list[FHIRDate], Field(min_length=1)] | None = None
    weeklyTemplate: AppointmentRecurrenceTemplateWeeklyTemplate | None = None
    monthlyTemplate: AppointmentRecurrenceTemplateMonthlyTemplate | None = None
    yearlyTemplate: AppointmentRecurrenceTemplateYearlyTemplate | None = None
    excludingDate: Annotated[list[FHIRDate], Field(min_length=1)] | None = None
    excludingRecurrenceId: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
class Appointment(DomainResourceModel):
    resourceType: Literal['Appointment']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['arrived', 'booked', 'cancelled', 'checked-in', 'entered-in-error', 'fulfilled', 'noshow', 'pending', 'proposed', 'waitlist']
    cancellationReason: fhir_types.CodeableConcept | None = None
    class_: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = Field(default=None, alias='class')
    serviceCategory: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    serviceType: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    specialty: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    appointmentType: fhir_types.CodeableConcept | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    priority: fhir_types.CodeableConcept | None = None
    description: FHIRString | None = None
    replaces: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    virtualService: Annotated[list[fhir_types.VirtualServiceDetail], Field(min_length=1)] | None = None
    supportingInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    previousAppointment: fhir_types.Reference | None = None
    originatingAppointment: fhir_types.Reference | None = None
    start: FHIRInstant | None = None
    end: FHIRInstant | None = None
    minutesDuration: FHIRPositiveInt | None = None
    requestedPeriod: Annotated[list[fhir_types.Period], Field(min_length=1)] | None = None
    slot: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    account: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    created: FHIRDateTime | None = None
    cancellationDate: FHIRDateTime | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    patientInstruction: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    subject: fhir_types.Reference | None = None
    participant: Annotated[list[AppointmentParticipant], Field(min_length=1)]
    recurrenceId: FHIRPositiveInt | None = None
    occurrenceChanged: StrictBool | None = None
    recurrenceTemplate: Annotated[list[AppointmentRecurrenceTemplate], Field(min_length=1)] | None = None

class AppointmentResponse(DomainResourceModel):
    resourceType: Literal['AppointmentResponse']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    appointment: fhir_types.Reference
    proposedNewTime: StrictBool | None = None
    start: FHIRInstant | None = None
    end: FHIRInstant | None = None
    participantType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    actor: fhir_types.Reference | None = None
    participantStatus: Literal['accepted', 'declined', 'entered-in-error', 'needs-action', 'tentative']
    comment: StrictStr | None = None
    recurring: StrictBool | None = None
    occurrenceDate: FHIRDate | None = None
    recurrenceId: FHIRPositiveInt | None = None

class ArtifactAssessmentContent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    informationType: Literal['change-request', 'classifier', 'comment', 'container', 'rating', 'response'] | None = None
    summary: StrictStr | None = None
    type: fhir_types.CodeableConcept | None = None
    classifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    quantity: fhir_types.Quantity | None = None
    author: fhir_types.Reference | None = None
    path: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    freeToShare: StrictBool | None = None
    component: Annotated[list[ArtifactAssessmentContent], Field(min_length=1)] | None = None
class ArtifactAssessment(DomainResourceModel):
    resourceType: Literal['ArtifactAssessment']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    title: FHIRString | None = None
    citeAsReference: fhir_types.Reference | None = None
    citeAsMarkdown: StrictStr | None = None
    date: FHIRDateTime | None = None
    copyright: StrictStr | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    artifactReference: fhir_types.Reference | None = None
    artifactCanonical: StrictStr | None = None
    artifactUri: StrictStr | None = None
    content: Annotated[list[ArtifactAssessmentContent], Field(min_length=1)] | None = None
    workflowStatus: Literal['applied', 'deferred', 'duplicate', 'entered-in-error', 'published', 'resolved-change-required', 'resolved-no-change', 'submitted', 'triaged', 'waiting-for-input'] | None = None
    disposition: Literal['not-persuasive', 'not-persuasive-with-modification', 'persuasive', 'persuasive-with-modification', 'unresolved'] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ArtifactAssessment':
        _present = sum(1 for _f in ('citeAsReference', 'citeAsMarkdown',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('citeAs[x] allows at most one value')
        _present = sum(1 for _f in ('artifactReference', 'artifactCanonical', 'artifactUri',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('artifact[x] requires exactly one value')
        return self

class AuditEventOutcome(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.Coding
    detail: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class AuditEventAgent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    role: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    who: fhir_types.Reference
    requestor: StrictBool | None = None
    location: fhir_types.Reference | None = None
    policy: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    networkReference: fhir_types.Reference | None = None
    networkUri: StrictStr | None = None
    networkString: FHIRString | None = None
    authorization: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'AuditEventAgent':
        _present = sum(1 for _f in ('networkReference', 'networkUri', 'networkString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('network[x] allows at most one value')
        return self
class AuditEventSource(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    site: fhir_types.Reference | None = None
    observer: fhir_types.Reference
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class AuditEventEntityDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueQuantity: fhir_types.Quantity | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueString: FHIRString | None = None
    valueBoolean: StrictBool | None = None
    valueInteger: FHIRInteger | None = None
    valueRange: fhir_types.Range | None = None
    valueRatio: fhir_types.Ratio | None = None
    valueTime: FHIRTime | None = None
    valueDateTime: FHIRDateTime | None = None
    valuePeriod: fhir_types.Period | None = None
    valueBase64Binary: StrictStr | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'AuditEventEntityDetail':
        _present = sum(1 for _f in ('valueQuantity', 'valueCodeableConcept', 'valueString', 'valueBoolean', 'valueInteger', 'valueRange', 'valueRatio', 'valueTime', 'valueDateTime', 'valuePeriod', 'valueBase64Binary',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class AuditEventEntity(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    what: fhir_types.Reference | None = None
    role: fhir_types.CodeableConcept | None = None
    securityLabel: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    query: StrictStr | None = None
    detail: Annotated[list[AuditEventEntityDetail], Field(min_length=1)] | None = None
    agent: Annotated[list[AuditEventAgent], Field(min_length=1)] | None = None
class AuditEvent(DomainResourceModel):
    resourceType: Literal['AuditEvent']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    action: Literal['C', 'D', 'E', 'R', 'U'] | None = None
    severity: Literal['alert', 'critical', 'debug', 'emergency', 'error', 'informational', 'notice', 'warning'] | None = None
    occurredPeriod: fhir_types.Period | None = None
    occurredDateTime: FHIRDateTime | None = None
    recorded: FHIRInstant
    outcome: AuditEventOutcome | None = None
    authorization: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    patient: fhir_types.Reference | None = None
    encounter: fhir_types.Reference | None = None
    agent: Annotated[list[AuditEventAgent], Field(min_length=1)]
    source: AuditEventSource
    entity: Annotated[list[AuditEventEntity], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'AuditEvent':
        _present = sum(1 for _f in ('occurredPeriod', 'occurredDateTime',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurred[x] allows at most one value')
        return self

class Basic(DomainResourceModel):
    resourceType: Literal['Basic']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    subject: fhir_types.Reference | None = None
    created: FHIRDateTime | None = None
    author: fhir_types.Reference | None = None

class Binary(DomainResourceModel):
    resourceType: Literal['Binary']
    contentType: FHIRCode
    securityContext: fhir_types.Reference | None = None
    data: StrictStr | None = None

class BiologicallyDerivedProductCollection(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    collector: fhir_types.Reference | None = None
    source: fhir_types.Reference | None = None
    collectedDateTime: FHIRDateTime | None = None
    collectedPeriod: fhir_types.Period | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'BiologicallyDerivedProductCollection':
        _present = sum(1 for _f in ('collectedDateTime', 'collectedPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('collected[x] allows at most one value')
        return self
class BiologicallyDerivedProductProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueBoolean: StrictBool | None = None
    valueInteger: FHIRInteger | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valuePeriod: fhir_types.Period | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    valueRatio: fhir_types.Ratio | None = None
    valueString: FHIRString | None = None
    valueAttachment: fhir_types.Attachment | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'BiologicallyDerivedProductProperty':
        _present = sum(1 for _f in ('valueBoolean', 'valueInteger', 'valueCodeableConcept', 'valuePeriod', 'valueQuantity', 'valueRange', 'valueRatio', 'valueString', 'valueAttachment',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class BiologicallyDerivedProduct(DomainResourceModel):
    resourceType: Literal['BiologicallyDerivedProduct']
    productCategory: fhir_types.Coding | None = None
    productCode: fhir_types.CodeableConcept | None = None
    parent: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    request: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    biologicalSourceEvent: fhir_types.Identifier | None = None
    processingFacility: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    division: FHIRString | None = None
    productStatus: fhir_types.Coding | None = None
    expirationDate: FHIRDateTime | None = None
    collection: BiologicallyDerivedProductCollection | None = None
    storageTempRequirements: fhir_types.Range | None = None
    property: Annotated[list[BiologicallyDerivedProductProperty], Field(min_length=1)] | None = None

class BiologicallyDerivedProductDispensePerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class BiologicallyDerivedProductDispense(DomainResourceModel):
    resourceType: Literal['BiologicallyDerivedProductDispense']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['allocated', 'entered-in-error', 'in-progress', 'issued', 'preparation', 'returned', 'unfulfilled', 'unknown']
    originRelationshipType: fhir_types.CodeableConcept | None = None
    product: fhir_types.Reference
    patient: fhir_types.Reference
    matchStatus: fhir_types.CodeableConcept | None = None
    performer: Annotated[list[BiologicallyDerivedProductDispensePerformer], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    preparedDate: FHIRDateTime | None = None
    whenHandedOver: FHIRDateTime | None = None
    destination: fhir_types.Reference | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    usageInstruction: FHIRString | None = None

class BodyStructureIncludedStructureBodyLandmarkOrientationDistanceFromLandmark(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    device: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    value: Annotated[list[fhir_types.Quantity], Field(min_length=1)] | None = None
class BodyStructureIncludedStructureBodyLandmarkOrientation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    landmarkDescription: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    clockFacePosition: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    distanceFromLandmark: Annotated[list[BodyStructureIncludedStructureBodyLandmarkOrientationDistanceFromLandmark], Field(min_length=1)] | None = None
    surfaceOrientation: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class BodyStructureIncludedStructure(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    structure: fhir_types.CodeableConcept
    laterality: fhir_types.CodeableConcept | None = None
    bodyLandmarkOrientation: Annotated[list[BodyStructureIncludedStructureBodyLandmarkOrientation], Field(min_length=1)] | None = None
    spatialReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    qualifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class BodyStructure(DomainResourceModel):
    resourceType: Literal['BodyStructure']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    morphology: fhir_types.CodeableConcept | None = None
    includedStructure: Annotated[list[BodyStructureIncludedStructure], Field(min_length=1)]
    excludedStructure: Annotated[list[BodyStructureIncludedStructure], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    image: Annotated[list[fhir_types.Attachment], Field(min_length=1)] | None = None
    patient: fhir_types.Reference

class BundleLink(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    relation: FHIRCode
    url: StrictStr
class BundleEntrySearch(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    mode: Literal['include', 'match', 'outcome'] | None = None
    score: FHIRDecimal | None = None
class BundleEntryRequest(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    method: Literal['DELETE', 'GET', 'HEAD', 'PATCH', 'POST', 'PUT']
    url: StrictStr
    ifNoneMatch: FHIRString | None = None
    ifModifiedSince: FHIRInstant | None = None
    ifMatch: FHIRString | None = None
    ifNoneExist: FHIRString | None = None
class BundleEntryResponse(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    status: FHIRString
    location: StrictStr | None = None
    etag: FHIRString | None = None
    lastModified: FHIRInstant | None = None
    outcome: dict[str, Any] | None = None
class BundleEntry(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    link: Annotated[list[BundleLink], Field(min_length=1)] | None = None
    fullUrl: StrictStr | None = None
    resource: dict[str, Any] | None = None
    search: BundleEntrySearch | None = None
    request: BundleEntryRequest | None = None
    response: BundleEntryResponse | None = None
class Bundle(DomainResourceModel):
    resourceType: Literal['Bundle']
    identifier: fhir_types.Identifier | None = None
    type: Literal['batch', 'batch-response', 'collection', 'document', 'history', 'message', 'searchset', 'subscription-notification', 'transaction', 'transaction-response']
    timestamp: FHIRInstant | None = None
    total: FHIRUnsignedInt | None = None
    link: Annotated[list[BundleLink], Field(min_length=1)] | None = None
    entry: Annotated[list[BundleEntry], Field(min_length=1)] | None = None
    signature: fhir_types.Signature | None = None
    issues: dict[str, Any] | None = None

class CapabilityStatementSoftware(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    version: FHIRString | None = None
    releaseDate: FHIRDateTime | None = None
class CapabilityStatementImplementation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: StrictStr
    url: StrictStr | None = None
    custodian: fhir_types.Reference | None = None
class CapabilityStatementRestSecurity(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    cors: StrictBool | None = None
    service: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    description: StrictStr | None = None
class CapabilityStatementRestResourceInteraction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: Literal['create', 'delete', 'history-instance', 'history-type', 'patch', 'read', 'search-type', 'update', 'vread']
    documentation: StrictStr | None = None
class CapabilityStatementRestResourceSearchParam(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    definition: StrictStr | None = None
    type: Literal['composite', 'date', 'number', 'quantity', 'reference', 'special', 'string', 'token', 'uri']
    documentation: StrictStr | None = None
class CapabilityStatementRestResourceOperation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    definition: StrictStr
    documentation: StrictStr | None = None
class CapabilityStatementRestResource(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: FHIRCode
    profile: StrictStr | None = None
    supportedProfile: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    documentation: StrictStr | None = None
    interaction: Annotated[list[CapabilityStatementRestResourceInteraction], Field(min_length=1)] | None = None
    versioning: Literal['no-version', 'versioned', 'versioned-update'] | None = None
    readHistory: StrictBool | None = None
    updateCreate: StrictBool | None = None
    conditionalCreate: StrictBool | None = None
    conditionalRead: Literal['full-support', 'modified-since', 'not-match', 'not-supported'] | None = None
    conditionalUpdate: StrictBool | None = None
    conditionalPatch: StrictBool | None = None
    conditionalDelete: Literal['multiple', 'not-supported', 'single'] | None = None
    referencePolicy: Annotated[list[Literal['enforced', 'literal', 'local', 'logical', 'resolves']], Field(min_length=1)] | None = None
    searchInclude: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    searchRevInclude: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    searchParam: Annotated[list[CapabilityStatementRestResourceSearchParam], Field(min_length=1)] | None = None
    operation: Annotated[list[CapabilityStatementRestResourceOperation], Field(min_length=1)] | None = None
class CapabilityStatementRestInteraction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: Literal['batch', 'history-system', 'search-system', 'transaction']
    documentation: StrictStr | None = None
class CapabilityStatementRest(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    mode: Literal['client', 'server']
    documentation: StrictStr | None = None
    security: CapabilityStatementRestSecurity | None = None
    resource: Annotated[list[CapabilityStatementRestResource], Field(min_length=1)] | None = None
    interaction: Annotated[list[CapabilityStatementRestInteraction], Field(min_length=1)] | None = None
    searchParam: Annotated[list[CapabilityStatementRestResourceSearchParam], Field(min_length=1)] | None = None
    operation: Annotated[list[CapabilityStatementRestResourceOperation], Field(min_length=1)] | None = None
    compartment: Annotated[list[StrictStr], Field(min_length=1)] | None = None
class CapabilityStatementMessagingEndpoint(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    protocol: fhir_types.Coding
    address: StrictStr
class CapabilityStatementMessagingSupportedMessage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    mode: Literal['receiver', 'sender']
    definition: StrictStr
class CapabilityStatementMessaging(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    endpoint: Annotated[list[CapabilityStatementMessagingEndpoint], Field(min_length=1)] | None = None
    reliableCache: FHIRUnsignedInt | None = None
    documentation: StrictStr | None = None
    supportedMessage: Annotated[list[CapabilityStatementMessagingSupportedMessage], Field(min_length=1)] | None = None
class CapabilityStatementDocument(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    mode: Literal['consumer', 'producer']
    documentation: StrictStr | None = None
    profile: StrictStr
class CapabilityStatement(DomainResourceModel):
    resourceType: Literal['CapabilityStatement']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    kind: Literal['capability', 'instance', 'requirements']
    instantiates: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    imports: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    software: CapabilityStatementSoftware | None = None
    implementation: CapabilityStatementImplementation | None = None
    fhirVersion: Literal['0.0', '0.0.80', '0.0.81', '0.0.82', '0.01', '0.05', '0.06', '0.11', '0.4', '0.4.0', '0.5', '0.5.0', '1.0', '1.0.0', '1.0.1', '1.0.2', '1.1', '1.1.0', '1.4', '1.4.0', '1.6', '1.6.0', '1.8', '1.8.0', '3.0', '3.0.0', '3.0.1', '3.0.2', '3.3', '3.3.0', '3.5', '3.5.0', '4.0', '4.0.0', '4.0.1', '4.1', '4.1.0', '4.2', '4.2.0', '4.3', '4.3.0', '4.3.0-cibuild', '4.3.0-snapshot1', '4.4', '4.4.0', '4.5', '4.5.0', '4.6', '4.6.0', '5.0', '5.0.0', '5.0.0-ballot', '5.0.0-cibuild', '5.0.0-draft-final', '5.0.0-snapshot1', '5.0.0-snapshot2', '5.0.0-snapshot3']
    format: Annotated[list[FHIRCode], Field(min_length=1)]
    patchFormat: Annotated[list[FHIRCode], Field(min_length=1)] | None = None
    acceptLanguage: Annotated[list[FHIRCode], Field(min_length=1)] | None = None
    implementationGuide: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    rest: Annotated[list[CapabilityStatementRest], Field(min_length=1)] | None = None
    messaging: Annotated[list[CapabilityStatementMessaging], Field(min_length=1)] | None = None
    document: Annotated[list[CapabilityStatementDocument], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CapabilityStatement':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class CarePlanActivity(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    performedActivity: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    progress: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    plannedActivityReference: fhir_types.Reference | None = None
class CarePlan(DomainResourceModel):
    resourceType: Literal['CarePlan']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiatesUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    replaces: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['active', 'completed', 'draft', 'entered-in-error', 'on-hold', 'revoked', 'unknown']
    intent: Literal['directive', 'option', 'order', 'plan', 'proposal']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    title: FHIRString | None = None
    description: FHIRString | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    period: fhir_types.Period | None = None
    created: FHIRDateTime | None = None
    custodian: fhir_types.Reference | None = None
    contributor: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    careTeam: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    addresses: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    goal: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    activity: Annotated[list[CarePlanActivity], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

class CareTeamParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    role: fhir_types.CodeableConcept | None = None
    member: fhir_types.Reference | None = None
    onBehalfOf: fhir_types.Reference | None = None
    coveragePeriod: fhir_types.Period | None = None
    coverageTiming: fhir_types.Timing | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CareTeamParticipant':
        _present = sum(1 for _f in ('coveragePeriod', 'coverageTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('coverage[x] allows at most one value')
        return self
class CareTeam(DomainResourceModel):
    resourceType: Literal['CareTeam']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'entered-in-error', 'inactive', 'proposed', 'suspended'] | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    subject: fhir_types.Reference | None = None
    period: fhir_types.Period | None = None
    participant: Annotated[list[CareTeamParticipant], Field(min_length=1)] | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    managingOrganization: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

class ChargeItemPerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class ChargeItem(DomainResourceModel):
    resourceType: Literal['ChargeItem']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    definitionUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    definitionCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    status: Literal['aborted', 'billable', 'billed', 'entered-in-error', 'not-billable', 'planned', 'unknown']
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrencePeriod: fhir_types.Period | None = None
    occurrenceTiming: fhir_types.Timing | None = None
    performer: Annotated[list[ChargeItemPerformer], Field(min_length=1)] | None = None
    performingOrganization: fhir_types.Reference | None = None
    requestingOrganization: fhir_types.Reference | None = None
    costCenter: fhir_types.Reference | None = None
    quantity: fhir_types.Quantity | None = None
    bodysite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    unitPriceComponent: fhir_types.MonetaryComponent | None = None
    totalPriceComponent: fhir_types.MonetaryComponent | None = None
    overrideReason: fhir_types.CodeableConcept | None = None
    enterer: fhir_types.Reference | None = None
    enteredDate: FHIRDateTime | None = None
    reason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    service: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    product: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    account: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    supportingInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ChargeItem':
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrencePeriod', 'occurrenceTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurrence[x] allows at most one value')
        return self

class ChargeItemDefinitionApplicability(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    condition: fhir_types.Expression | None = None
    effectivePeriod: fhir_types.Period | None = None
    relatedArtifact: fhir_types.RelatedArtifact | None = None
class ChargeItemDefinitionPropertyGroup(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    applicability: Annotated[list[ChargeItemDefinitionApplicability], Field(min_length=1)] | None = None
    priceComponent: Annotated[list[fhir_types.MonetaryComponent], Field(min_length=1)] | None = None
class ChargeItemDefinition(DomainResourceModel):
    resourceType: Literal['ChargeItemDefinition']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    derivedFromUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    partOf: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    replaces: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    code: fhir_types.CodeableConcept | None = None
    instance: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    applicability: Annotated[list[ChargeItemDefinitionApplicability], Field(min_length=1)] | None = None
    propertyGroup: Annotated[list[ChargeItemDefinitionPropertyGroup], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ChargeItemDefinition':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class CitationSummary(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    style: fhir_types.CodeableConcept | None = None
    text: StrictStr
class CitationClassification(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    classifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class CitationStatusDate(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    activity: fhir_types.CodeableConcept
    actual: StrictBool | None = None
    period: fhir_types.Period
class CitationCitedArtifactVersion(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    value: FHIRString
    baseCitation: fhir_types.Reference | None = None
class CitationCitedArtifactStatusDate(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    activity: fhir_types.CodeableConcept
    actual: StrictBool | None = None
    period: fhir_types.Period
class CitationCitedArtifactTitle(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    language: fhir_types.CodeableConcept | None = None
    text: StrictStr
class CitationCitedArtifactAbstract(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    language: fhir_types.CodeableConcept | None = None
    text: StrictStr
    copyright: StrictStr | None = None
class CitationCitedArtifactPart(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    value: FHIRString | None = None
    baseCitation: fhir_types.Reference | None = None
class CitationCitedArtifactRelatesTo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['amended-with', 'amends', 'appended-with', 'appends', 'citation', 'cite-as', 'cited-by', 'cites', 'comment-in', 'comments-on', 'composed-of', 'contained-in', 'contains', 'correction-in', 'corrects', 'created-with', 'depends-on', 'derived-from', 'documentation', 'documents', 'justification', 'part-of', 'predecessor', 'replaced-with', 'replaces', 'reprint', 'reprint-of', 'retracted-by', 'retracts', 'signs', 'similar-to', 'specification-of', 'successor', 'supported-with', 'supports', 'transformed-into', 'transformed-with', 'transforms']
    classifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    label: FHIRString | None = None
    display: FHIRString | None = None
    citation: StrictStr | None = None
    document: fhir_types.Attachment | None = None
    resource: StrictStr | None = None
    resourceReference: fhir_types.Reference | None = None
class CitationCitedArtifactPublicationFormPublishedIn(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    title: FHIRString | None = None
    publisher: fhir_types.Reference | None = None
    publisherLocation: FHIRString | None = None
class CitationCitedArtifactPublicationForm(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    publishedIn: CitationCitedArtifactPublicationFormPublishedIn | None = None
    citedMedium: fhir_types.CodeableConcept | None = None
    volume: FHIRString | None = None
    issue: FHIRString | None = None
    articleDate: FHIRDateTime | None = None
    publicationDateText: FHIRString | None = None
    publicationDateSeason: FHIRString | None = None
    lastRevisionDate: FHIRDateTime | None = None
    language: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    accessionNumber: FHIRString | None = None
    pageString: FHIRString | None = None
    firstPage: FHIRString | None = None
    lastPage: FHIRString | None = None
    pageCount: FHIRString | None = None
    copyright: StrictStr | None = None
class CitationCitedArtifactWebLocation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    classifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    url: StrictStr | None = None
class CitationCitedArtifactClassification(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    classifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    artifactAssessment: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class CitationCitedArtifactContributorshipEntryContributionInstance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    time: FHIRDateTime | None = None
class CitationCitedArtifactContributorshipEntry(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    contributor: fhir_types.Reference
    forenameInitials: FHIRString | None = None
    affiliation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    contributionType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    role: fhir_types.CodeableConcept | None = None
    contributionInstance: Annotated[list[CitationCitedArtifactContributorshipEntryContributionInstance], Field(min_length=1)] | None = None
    correspondingContact: StrictBool | None = None
    rankingOrder: FHIRPositiveInt | None = None
class CitationCitedArtifactContributorshipSummary(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    style: fhir_types.CodeableConcept | None = None
    source: fhir_types.CodeableConcept | None = None
    value: StrictStr
class CitationCitedArtifactContributorship(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    complete: StrictBool | None = None
    entry: Annotated[list[CitationCitedArtifactContributorshipEntry], Field(min_length=1)] | None = None
    summary: Annotated[list[CitationCitedArtifactContributorshipSummary], Field(min_length=1)] | None = None
class CitationCitedArtifact(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    relatedIdentifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    dateAccessed: FHIRDateTime | None = None
    version: CitationCitedArtifactVersion | None = None
    currentState: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    statusDate: Annotated[list[CitationCitedArtifactStatusDate], Field(min_length=1)] | None = None
    title: Annotated[list[CitationCitedArtifactTitle], Field(min_length=1)] | None = None
    abstract: Annotated[list[CitationCitedArtifactAbstract], Field(min_length=1)] | None = None
    part: CitationCitedArtifactPart | None = None
    relatesTo: Annotated[list[CitationCitedArtifactRelatesTo], Field(min_length=1)] | None = None
    publicationForm: Annotated[list[CitationCitedArtifactPublicationForm], Field(min_length=1)] | None = None
    webLocation: Annotated[list[CitationCitedArtifactWebLocation], Field(min_length=1)] | None = None
    classification: Annotated[list[CitationCitedArtifactClassification], Field(min_length=1)] | None = None
    contributorship: CitationCitedArtifactContributorship | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
class Citation(DomainResourceModel):
    resourceType: Literal['Citation']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    summary: Annotated[list[CitationSummary], Field(min_length=1)] | None = None
    classification: Annotated[list[CitationClassification], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    currentState: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    statusDate: Annotated[list[CitationStatusDate], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    citedArtifact: CitationCitedArtifact | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Citation':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class ClaimRelated(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    claim: fhir_types.Reference | None = None
    relationship: fhir_types.CodeableConcept | None = None
    reference: fhir_types.Identifier | None = None
class ClaimPayee(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    party: fhir_types.Reference | None = None
class ClaimEvent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    whenDateTime: FHIRDateTime | None = None
    whenPeriod: fhir_types.Period | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ClaimEvent':
        _present = sum(1 for _f in ('whenDateTime', 'whenPeriod',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('when[x] requires exactly one value')
        return self
class ClaimCareTeam(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    provider: fhir_types.Reference
    responsible: StrictBool | None = None
    role: fhir_types.CodeableConcept | None = None
    specialty: fhir_types.CodeableConcept | None = None
class ClaimSupportingInfo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    category: fhir_types.CodeableConcept
    code: fhir_types.CodeableConcept | None = None
    timingDate: FHIRDate | None = None
    timingPeriod: fhir_types.Period | None = None
    valueBoolean: StrictBool | None = None
    valueString: FHIRString | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueReference: fhir_types.Reference | None = None
    valueIdentifier: fhir_types.Identifier | None = None
    reason: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ClaimSupportingInfo':
        _present = sum(1 for _f in ('timingDate', 'timingPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('timing[x] allows at most one value')
        _present = sum(1 for _f in ('valueBoolean', 'valueString', 'valueQuantity', 'valueAttachment', 'valueReference', 'valueIdentifier',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class ClaimDiagnosis(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    diagnosisCodeableConcept: fhir_types.CodeableConcept | None = None
    diagnosisReference: fhir_types.Reference | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    onAdmission: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ClaimDiagnosis':
        _present = sum(1 for _f in ('diagnosisCodeableConcept', 'diagnosisReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('diagnosis[x] requires exactly one value')
        return self
class ClaimProcedure(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    date: FHIRDateTime | None = None
    procedureCodeableConcept: fhir_types.CodeableConcept | None = None
    procedureReference: fhir_types.Reference | None = None
    udi: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ClaimProcedure':
        _present = sum(1 for _f in ('procedureCodeableConcept', 'procedureReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('procedure[x] requires exactly one value')
        return self
class ClaimInsurance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    focal: StrictBool
    identifier: fhir_types.Identifier | None = None
    coverage: fhir_types.Reference
    businessArrangement: FHIRString | None = None
    preAuthRef: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    claimResponse: fhir_types.Reference | None = None
class ClaimAccident(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    date: FHIRDate
    type: fhir_types.CodeableConcept | None = None
    locationAddress: fhir_types.Address | None = None
    locationReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ClaimAccident':
        _present = sum(1 for _f in ('locationAddress', 'locationReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('location[x] allows at most one value')
        return self
class ClaimItemBodySite(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    site: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)]
    subSite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class ClaimItemDetailSubDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    revenue: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept | None = None
    productOrServiceEnd: fhir_types.CodeableConcept | None = None
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    programCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    patientPaid: fhir_types.Money | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    tax: fhir_types.Money | None = None
    net: fhir_types.Money | None = None
    udi: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class ClaimItemDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    revenue: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept | None = None
    productOrServiceEnd: fhir_types.CodeableConcept | None = None
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    programCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    patientPaid: fhir_types.Money | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    tax: fhir_types.Money | None = None
    net: fhir_types.Money | None = None
    udi: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    subDetail: Annotated[list[ClaimItemDetailSubDetail], Field(min_length=1)] | None = None
class ClaimItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    careTeamSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    diagnosisSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    procedureSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    informationSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    revenue: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept | None = None
    productOrServiceEnd: fhir_types.CodeableConcept | None = None
    request: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    programCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    servicedDate: FHIRDate | None = None
    servicedPeriod: fhir_types.Period | None = None
    locationCodeableConcept: fhir_types.CodeableConcept | None = None
    locationAddress: fhir_types.Address | None = None
    locationReference: fhir_types.Reference | None = None
    patientPaid: fhir_types.Money | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    tax: fhir_types.Money | None = None
    net: fhir_types.Money | None = None
    udi: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    bodySite: Annotated[list[ClaimItemBodySite], Field(min_length=1)] | None = None
    encounter: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    detail: Annotated[list[ClaimItemDetail], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ClaimItem':
        _present = sum(1 for _f in ('servicedDate', 'servicedPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('serviced[x] allows at most one value')
        _present = sum(1 for _f in ('locationCodeableConcept', 'locationAddress', 'locationReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('location[x] allows at most one value')
        return self
class Claim(DomainResourceModel):
    resourceType: Literal['Claim']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    type: fhir_types.CodeableConcept
    subType: fhir_types.CodeableConcept | None = None
    use: Literal['claim', 'preauthorization', 'predetermination']
    patient: fhir_types.Reference
    billablePeriod: fhir_types.Period | None = None
    created: FHIRDateTime
    enterer: fhir_types.Reference | None = None
    insurer: fhir_types.Reference | None = None
    provider: fhir_types.Reference | None = None
    priority: fhir_types.CodeableConcept | None = None
    fundsReserve: fhir_types.CodeableConcept | None = None
    related: Annotated[list[ClaimRelated], Field(min_length=1)] | None = None
    prescription: fhir_types.Reference | None = None
    originalPrescription: fhir_types.Reference | None = None
    payee: ClaimPayee | None = None
    referral: fhir_types.Reference | None = None
    encounter: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    facility: fhir_types.Reference | None = None
    diagnosisRelatedGroup: fhir_types.CodeableConcept | None = None
    event: Annotated[list[ClaimEvent], Field(min_length=1)] | None = None
    careTeam: Annotated[list[ClaimCareTeam], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[ClaimSupportingInfo], Field(min_length=1)] | None = None
    diagnosis: Annotated[list[ClaimDiagnosis], Field(min_length=1)] | None = None
    procedure: Annotated[list[ClaimProcedure], Field(min_length=1)] | None = None
    insurance: Annotated[list[ClaimInsurance], Field(min_length=1)] | None = None
    accident: ClaimAccident | None = None
    patientPaid: fhir_types.Money | None = None
    item: Annotated[list[ClaimItem], Field(min_length=1)] | None = None
    total: fhir_types.Money | None = None

class ClaimResponseEvent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    whenDateTime: FHIRDateTime | None = None
    whenPeriod: fhir_types.Period | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ClaimResponseEvent':
        _present = sum(1 for _f in ('whenDateTime', 'whenPeriod',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('when[x] requires exactly one value')
        return self
class ClaimResponseItemReviewOutcome(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    decision: fhir_types.CodeableConcept | None = None
    reason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    preAuthRef: FHIRString | None = None
    preAuthPeriod: fhir_types.Period | None = None
class ClaimResponseItemAdjudication(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept
    reason: fhir_types.CodeableConcept | None = None
    amount: fhir_types.Money | None = None
    quantity: fhir_types.Quantity | None = None
class ClaimResponseItemDetailSubDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    subDetailSequence: FHIRPositiveInt
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    reviewOutcome: ClaimResponseItemReviewOutcome | None = None
    adjudication: Annotated[list[ClaimResponseItemAdjudication], Field(min_length=1)] | None = None
class ClaimResponseItemDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    detailSequence: FHIRPositiveInt
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    reviewOutcome: ClaimResponseItemReviewOutcome | None = None
    adjudication: Annotated[list[ClaimResponseItemAdjudication], Field(min_length=1)] | None = None
    subDetail: Annotated[list[ClaimResponseItemDetailSubDetail], Field(min_length=1)] | None = None
class ClaimResponseItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemSequence: FHIRPositiveInt
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    reviewOutcome: ClaimResponseItemReviewOutcome | None = None
    adjudication: Annotated[list[ClaimResponseItemAdjudication], Field(min_length=1)] | None = None
    detail: Annotated[list[ClaimResponseItemDetail], Field(min_length=1)] | None = None
class ClaimResponseAddItemBodySite(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    site: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)]
    subSite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class ClaimResponseAddItemDetailSubDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    revenue: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept | None = None
    productOrServiceEnd: fhir_types.CodeableConcept | None = None
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    tax: fhir_types.Money | None = None
    net: fhir_types.Money | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    reviewOutcome: ClaimResponseItemReviewOutcome | None = None
    adjudication: Annotated[list[ClaimResponseItemAdjudication], Field(min_length=1)] | None = None
class ClaimResponseAddItemDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    revenue: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept | None = None
    productOrServiceEnd: fhir_types.CodeableConcept | None = None
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    tax: fhir_types.Money | None = None
    net: fhir_types.Money | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    reviewOutcome: ClaimResponseItemReviewOutcome | None = None
    adjudication: Annotated[list[ClaimResponseItemAdjudication], Field(min_length=1)] | None = None
    subDetail: Annotated[list[ClaimResponseAddItemDetailSubDetail], Field(min_length=1)] | None = None
class ClaimResponseAddItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    detailSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    subdetailSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    provider: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    revenue: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept | None = None
    productOrServiceEnd: fhir_types.CodeableConcept | None = None
    request: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    programCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    servicedDate: FHIRDate | None = None
    servicedPeriod: fhir_types.Period | None = None
    locationCodeableConcept: fhir_types.CodeableConcept | None = None
    locationAddress: fhir_types.Address | None = None
    locationReference: fhir_types.Reference | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    tax: fhir_types.Money | None = None
    net: fhir_types.Money | None = None
    bodySite: Annotated[list[ClaimResponseAddItemBodySite], Field(min_length=1)] | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    reviewOutcome: ClaimResponseItemReviewOutcome | None = None
    adjudication: Annotated[list[ClaimResponseItemAdjudication], Field(min_length=1)] | None = None
    detail: Annotated[list[ClaimResponseAddItemDetail], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ClaimResponseAddItem':
        _present = sum(1 for _f in ('servicedDate', 'servicedPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('serviced[x] allows at most one value')
        _present = sum(1 for _f in ('locationCodeableConcept', 'locationAddress', 'locationReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('location[x] allows at most one value')
        return self
class ClaimResponseTotal(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept
    amount: fhir_types.Money
class ClaimResponsePayment(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    adjustment: fhir_types.Money | None = None
    adjustmentReason: fhir_types.CodeableConcept | None = None
    date: FHIRDate | None = None
    amount: fhir_types.Money
    identifier: fhir_types.Identifier | None = None
class ClaimResponseProcessNote(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    number: FHIRPositiveInt | None = None
    type: fhir_types.CodeableConcept | None = None
    text: FHIRString
    language: fhir_types.CodeableConcept | None = None
class ClaimResponseInsurance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    focal: StrictBool
    coverage: fhir_types.Reference
    businessArrangement: FHIRString | None = None
    claimResponse: fhir_types.Reference | None = None
class ClaimResponseError(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemSequence: FHIRPositiveInt | None = None
    detailSequence: FHIRPositiveInt | None = None
    subDetailSequence: FHIRPositiveInt | None = None
    code: fhir_types.CodeableConcept
    expression: Annotated[list[FHIRString], Field(min_length=1)] | None = None
class ClaimResponse(DomainResourceModel):
    resourceType: Literal['ClaimResponse']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    type: fhir_types.CodeableConcept
    subType: fhir_types.CodeableConcept | None = None
    use: Literal['claim', 'preauthorization', 'predetermination']
    patient: fhir_types.Reference
    created: FHIRDateTime
    insurer: fhir_types.Reference | None = None
    requestor: fhir_types.Reference | None = None
    request: fhir_types.Reference | None = None
    outcome: Literal['complete', 'error', 'partial', 'queued']
    decision: fhir_types.CodeableConcept | None = None
    disposition: FHIRString | None = None
    preAuthRef: FHIRString | None = None
    preAuthPeriod: fhir_types.Period | None = None
    event: Annotated[list[ClaimResponseEvent], Field(min_length=1)] | None = None
    payeeType: fhir_types.CodeableConcept | None = None
    encounter: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    diagnosisRelatedGroup: fhir_types.CodeableConcept | None = None
    item: Annotated[list[ClaimResponseItem], Field(min_length=1)] | None = None
    addItem: Annotated[list[ClaimResponseAddItem], Field(min_length=1)] | None = None
    adjudication: Annotated[list[ClaimResponseItemAdjudication], Field(min_length=1)] | None = None
    total: Annotated[list[ClaimResponseTotal], Field(min_length=1)] | None = None
    payment: ClaimResponsePayment | None = None
    fundsReserve: fhir_types.CodeableConcept | None = None
    formCode: fhir_types.CodeableConcept | None = None
    form: fhir_types.Attachment | None = None
    processNote: Annotated[list[ClaimResponseProcessNote], Field(min_length=1)] | None = None
    communicationRequest: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    insurance: Annotated[list[ClaimResponseInsurance], Field(min_length=1)] | None = None
    error: Annotated[list[ClaimResponseError], Field(min_length=1)] | None = None

class ClinicalImpressionFinding(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    item: fhir_types.CodeableReference | None = None
    basis: FHIRString | None = None
class ClinicalImpression(DomainResourceModel):
    resourceType: Literal['ClinicalImpression']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['completed', 'entered-in-error', 'in-progress', 'not-done', 'on-hold', 'preparation', 'stopped', 'unknown']
    statusReason: fhir_types.CodeableConcept | None = None
    description: FHIRString | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    effectiveDateTime: FHIRDateTime | None = None
    effectivePeriod: fhir_types.Period | None = None
    date: FHIRDateTime | None = None
    performer: fhir_types.Reference | None = None
    previous: fhir_types.Reference | None = None
    problem: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    changePattern: fhir_types.CodeableConcept | None = None
    protocol: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    summary: FHIRString | None = None
    finding: Annotated[list[ClinicalImpressionFinding], Field(min_length=1)] | None = None
    prognosisCodeableConcept: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    prognosisReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ClinicalImpression':
        _present = sum(1 for _f in ('effectiveDateTime', 'effectivePeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('effective[x] allows at most one value')
        return self

class ClinicalUseDefinitionContraindicationOtherTherapy(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    relationshipType: fhir_types.CodeableConcept
    treatment: fhir_types.CodeableReference
class ClinicalUseDefinitionContraindication(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    diseaseSymptomProcedure: fhir_types.CodeableReference | None = None
    diseaseStatus: fhir_types.CodeableReference | None = None
    comorbidity: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    indication: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    applicability: fhir_types.Expression | None = None
    otherTherapy: Annotated[list[ClinicalUseDefinitionContraindicationOtherTherapy], Field(min_length=1)] | None = None
class ClinicalUseDefinitionIndication(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    diseaseSymptomProcedure: fhir_types.CodeableReference | None = None
    diseaseStatus: fhir_types.CodeableReference | None = None
    comorbidity: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    intendedEffect: fhir_types.CodeableReference | None = None
    durationRange: fhir_types.Range | None = None
    durationString: FHIRString | None = None
    undesirableEffect: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    applicability: fhir_types.Expression | None = None
    otherTherapy: Annotated[list[ClinicalUseDefinitionContraindicationOtherTherapy], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ClinicalUseDefinitionIndication':
        _present = sum(1 for _f in ('durationRange', 'durationString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('duration[x] allows at most one value')
        return self
class ClinicalUseDefinitionInteractionInteractant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemReference: fhir_types.Reference | None = None
    itemCodeableConcept: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ClinicalUseDefinitionInteractionInteractant':
        _present = sum(1 for _f in ('itemReference', 'itemCodeableConcept',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('item[x] requires exactly one value')
        return self
class ClinicalUseDefinitionInteraction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    interactant: Annotated[list[ClinicalUseDefinitionInteractionInteractant], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    effect: fhir_types.CodeableReference | None = None
    incidence: fhir_types.CodeableConcept | None = None
    management: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class ClinicalUseDefinitionUndesirableEffect(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    symptomConditionEffect: fhir_types.CodeableReference | None = None
    classification: fhir_types.CodeableConcept | None = None
    frequencyOfOccurrence: fhir_types.CodeableConcept | None = None
class ClinicalUseDefinitionWarning(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    code: fhir_types.CodeableConcept | None = None
class ClinicalUseDefinition(DomainResourceModel):
    resourceType: Literal['ClinicalUseDefinition']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    type: Literal['contraindication', 'indication', 'interaction', 'undesirable-effect', 'warning']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    subject: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: fhir_types.CodeableConcept | None = None
    contraindication: ClinicalUseDefinitionContraindication | None = None
    indication: ClinicalUseDefinitionIndication | None = None
    interaction: ClinicalUseDefinitionInteraction | None = None
    population: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    library: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    undesirableEffect: ClinicalUseDefinitionUndesirableEffect | None = None
    warning: ClinicalUseDefinitionWarning | None = None

class CodeSystemFilter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    description: FHIRString | None = None
    operator: Annotated[list[Literal['=', 'child-of', 'descendent-leaf', 'descendent-of', 'exists', 'generalizes', 'in', 'is-a', 'is-not-a', 'not-in', 'regex']], Field(min_length=1)]
    value: FHIRString
class CodeSystemProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    uri: StrictStr | None = None
    description: FHIRString | None = None
    type: Literal['Coding', 'boolean', 'code', 'dateTime', 'decimal', 'integer', 'string']
class CodeSystemConceptDesignation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    language: FHIRCode | None = None
    use: fhir_types.Coding | None = None
    additionalUse: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    value: FHIRString
class CodeSystemConceptProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    valueCode: FHIRCode | None = None
    valueCoding: fhir_types.Coding | None = None
    valueString: FHIRString | None = None
    valueInteger: FHIRInteger | None = None
    valueBoolean: StrictBool | None = None
    valueDateTime: FHIRDateTime | None = None
    valueDecimal: FHIRDecimal | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CodeSystemConceptProperty':
        _present = sum(1 for _f in ('valueCode', 'valueCoding', 'valueString', 'valueInteger', 'valueBoolean', 'valueDateTime', 'valueDecimal',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class CodeSystemConcept(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    display: FHIRString | None = None
    definition: FHIRString | None = None
    designation: Annotated[list[CodeSystemConceptDesignation], Field(min_length=1)] | None = None
    property: Annotated[list[CodeSystemConceptProperty], Field(min_length=1)] | None = None
    concept: Annotated[list[CodeSystemConcept], Field(min_length=1)] | None = None
class CodeSystem(DomainResourceModel):
    resourceType: Literal['CodeSystem']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    topic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    caseSensitive: StrictBool | None = None
    valueSet: StrictStr | None = None
    hierarchyMeaning: Literal['classified-with', 'grouped-by', 'is-a', 'part-of'] | None = None
    compositional: StrictBool | None = None
    versionNeeded: StrictBool | None = None
    content: Literal['complete', 'example', 'fragment', 'not-present', 'supplement']
    supplements: StrictStr | None = None
    count: FHIRUnsignedInt | None = None
    filter: Annotated[list[CodeSystemFilter], Field(min_length=1)] | None = None
    property: Annotated[list[CodeSystemProperty], Field(min_length=1)] | None = None
    concept: Annotated[list[CodeSystemConcept], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CodeSystem':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class CommunicationPayload(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    contentAttachment: fhir_types.Attachment | None = None
    contentReference: fhir_types.Reference | None = None
    contentCodeableConcept: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CommunicationPayload':
        _present = sum(1 for _f in ('contentAttachment', 'contentReference', 'contentCodeableConcept',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('content[x] requires exactly one value')
        return self
class Communication(DomainResourceModel):
    resourceType: Literal['Communication']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiatesUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    inResponseTo: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['completed', 'entered-in-error', 'in-progress', 'not-done', 'on-hold', 'preparation', 'stopped', 'unknown']
    statusReason: fhir_types.CodeableConcept | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    medium: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    subject: fhir_types.Reference | None = None
    topic: fhir_types.CodeableConcept | None = None
    about: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    encounter: fhir_types.Reference | None = None
    sent: FHIRDateTime | None = None
    received: FHIRDateTime | None = None
    recipient: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    sender: fhir_types.Reference | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    payload: Annotated[list[CommunicationPayload], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

class CommunicationRequestPayload(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    contentAttachment: fhir_types.Attachment | None = None
    contentReference: fhir_types.Reference | None = None
    contentCodeableConcept: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CommunicationRequestPayload':
        _present = sum(1 for _f in ('contentAttachment', 'contentReference', 'contentCodeableConcept',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('content[x] requires exactly one value')
        return self
class CommunicationRequest(DomainResourceModel):
    resourceType: Literal['CommunicationRequest']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    replaces: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    groupIdentifier: fhir_types.Identifier | None = None
    status: Literal['active', 'completed', 'draft', 'entered-in-error', 'on-hold', 'revoked', 'unknown']
    statusReason: fhir_types.CodeableConcept | None = None
    intent: Literal['directive', 'filler-order', 'instance-order', 'option', 'order', 'original-order', 'plan', 'proposal', 'reflex-order']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    doNotPerform: StrictBool | None = None
    medium: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    subject: fhir_types.Reference | None = None
    about: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    encounter: fhir_types.Reference | None = None
    payload: Annotated[list[CommunicationRequestPayload], Field(min_length=1)] | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrencePeriod: fhir_types.Period | None = None
    authoredOn: FHIRDateTime | None = None
    requester: fhir_types.Reference | None = None
    recipient: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    informationProvider: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CommunicationRequest':
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrencePeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurrence[x] allows at most one value')
        return self

class CompartmentDefinitionResource(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    param: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    documentation: FHIRString | None = None
    startParam: StrictStr | None = None
    endParam: StrictStr | None = None
class CompartmentDefinition(DomainResourceModel):
    resourceType: Literal['CompartmentDefinition']
    url: StrictStr
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    code: Literal['Device', 'Encounter', 'EpisodeOfCare', 'Patient', 'Practitioner', 'RelatedPerson']
    search: StrictBool
    resource: Annotated[list[CompartmentDefinitionResource], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CompartmentDefinition':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class CompositionAttester(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    mode: fhir_types.CodeableConcept
    time: FHIRDateTime | None = None
    party: fhir_types.Reference | None = None
class CompositionEvent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
    detail: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
class CompositionSection(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    title: FHIRString | None = None
    code: fhir_types.CodeableConcept | None = None
    author: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    focus: fhir_types.Reference | None = None
    text: fhir_types.Narrative | None = None
    orderedBy: fhir_types.CodeableConcept | None = None
    entry: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    emptyReason: fhir_types.CodeableConcept | None = None
    section: Annotated[list[CompositionSection], Field(min_length=1)] | None = None
class Composition(DomainResourceModel):
    resourceType: Literal['Composition']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    status: Literal['amended', 'appended', 'cancelled', 'corrected', 'deprecated', 'entered-in-error', 'final', 'partial', 'preliminary', 'registered', 'unknown']
    type: fhir_types.CodeableConcept
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    subject: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    encounter: fhir_types.Reference | None = None
    date: FHIRDateTime
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    author: Annotated[list[fhir_types.Reference], Field(min_length=1)]
    name: FHIRString | None = None
    title: FHIRString
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    attester: Annotated[list[CompositionAttester], Field(min_length=1)] | None = None
    custodian: fhir_types.Reference | None = None
    relatesTo: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    event: Annotated[list[CompositionEvent], Field(min_length=1)] | None = None
    section: Annotated[list[CompositionSection], Field(min_length=1)] | None = None

class ConceptMapProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    uri: StrictStr | None = None
    description: FHIRString | None = None
    type: Literal['Coding', 'boolean', 'code', 'dateTime', 'decimal', 'integer', 'string']
    system: StrictStr | None = None
class ConceptMapAdditionalAttribute(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    uri: StrictStr | None = None
    description: FHIRString | None = None
    type: Literal['Coding', 'Quantity', 'boolean', 'code', 'string']
class ConceptMapGroupElementTargetProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    valueCoding: fhir_types.Coding | None = None
    valueString: FHIRString | None = None
    valueInteger: FHIRInteger | None = None
    valueBoolean: StrictBool | None = None
    valueDateTime: FHIRDateTime | None = None
    valueDecimal: FHIRDecimal | None = None
    valueCode: FHIRCode | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ConceptMapGroupElementTargetProperty':
        _present = sum(1 for _f in ('valueCoding', 'valueString', 'valueInteger', 'valueBoolean', 'valueDateTime', 'valueDecimal', 'valueCode',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class ConceptMapGroupElementTargetDependsOn(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    attribute: FHIRCode
    valueCode: FHIRCode | None = None
    valueCoding: fhir_types.Coding | None = None
    valueString: FHIRString | None = None
    valueBoolean: StrictBool | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueSet: StrictStr | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ConceptMapGroupElementTargetDependsOn':
        _present = sum(1 for _f in ('valueCode', 'valueCoding', 'valueString', 'valueBoolean', 'valueQuantity',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class ConceptMapGroupElementTarget(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode | None = None
    display: FHIRString | None = None
    valueSet: StrictStr | None = None
    relationship: Literal['equivalent', 'not-related-to', 'related-to', 'source-is-broader-than-target', 'source-is-narrower-than-target']
    comment: FHIRString | None = None
    property: Annotated[list[ConceptMapGroupElementTargetProperty], Field(min_length=1)] | None = None
    dependsOn: Annotated[list[ConceptMapGroupElementTargetDependsOn], Field(min_length=1)] | None = None
    product: Annotated[list[ConceptMapGroupElementTargetDependsOn], Field(min_length=1)] | None = None
class ConceptMapGroupElement(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode | None = None
    display: FHIRString | None = None
    valueSet: StrictStr | None = None
    noMap: StrictBool | None = None
    target: Annotated[list[ConceptMapGroupElementTarget], Field(min_length=1)] | None = None
class ConceptMapGroupUnmapped(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    mode: Literal['fixed', 'other-map', 'use-source-code']
    code: FHIRCode | None = None
    display: FHIRString | None = None
    valueSet: StrictStr | None = None
    relationship: Literal['equivalent', 'not-related-to', 'related-to', 'source-is-broader-than-target', 'source-is-narrower-than-target'] | None = None
    otherMap: StrictStr | None = None
class ConceptMapGroup(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    source: StrictStr | None = None
    target: StrictStr | None = None
    element: Annotated[list[ConceptMapGroupElement], Field(min_length=1)]
    unmapped: ConceptMapGroupUnmapped | None = None
class ConceptMap(DomainResourceModel):
    resourceType: Literal['ConceptMap']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    topic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    property: Annotated[list[ConceptMapProperty], Field(min_length=1)] | None = None
    additionalAttribute: Annotated[list[ConceptMapAdditionalAttribute], Field(min_length=1)] | None = None
    sourceScopeUri: StrictStr | None = None
    sourceScopeCanonical: StrictStr | None = None
    targetScopeUri: StrictStr | None = None
    targetScopeCanonical: StrictStr | None = None
    group: Annotated[list[ConceptMapGroup], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ConceptMap':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        _present = sum(1 for _f in ('sourceScopeUri', 'sourceScopeCanonical',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('sourceScope[x] allows at most one value')
        _present = sum(1 for _f in ('targetScopeUri', 'targetScopeCanonical',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('targetScope[x] allows at most one value')
        return self

class ConditionParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class ConditionStage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    summary: fhir_types.CodeableConcept | None = None
    assessment: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
class Condition(DomainResourceModel):
    resourceType: Literal['Condition']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    clinicalStatus: fhir_types.CodeableConcept
    verificationStatus: fhir_types.CodeableConcept | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    severity: fhir_types.CodeableConcept | None = None
    code: fhir_types.CodeableConcept | None = None
    bodySite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    onsetDateTime: FHIRDateTime | None = None
    onsetAge: fhir_types.Age | None = None
    onsetPeriod: fhir_types.Period | None = None
    onsetRange: fhir_types.Range | None = None
    onsetString: FHIRString | None = None
    abatementDateTime: FHIRDateTime | None = None
    abatementAge: fhir_types.Age | None = None
    abatementPeriod: fhir_types.Period | None = None
    abatementRange: fhir_types.Range | None = None
    abatementString: FHIRString | None = None
    recordedDate: FHIRDateTime | None = None
    participant: Annotated[list[ConditionParticipant], Field(min_length=1)] | None = None
    stage: Annotated[list[ConditionStage], Field(min_length=1)] | None = None
    evidence: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Condition':
        _present = sum(1 for _f in ('onsetDateTime', 'onsetAge', 'onsetPeriod', 'onsetRange', 'onsetString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('onset[x] allows at most one value')
        _present = sum(1 for _f in ('abatementDateTime', 'abatementAge', 'abatementPeriod', 'abatementRange', 'abatementString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('abatement[x] allows at most one value')
        return self

class ConditionDefinitionObservation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept | None = None
    code: fhir_types.CodeableConcept | None = None
class ConditionDefinitionMedication(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept | None = None
    code: fhir_types.CodeableConcept | None = None
class ConditionDefinitionPrecondition(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['sensitive', 'specific']
    code: fhir_types.CodeableConcept
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueQuantity: fhir_types.Quantity | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ConditionDefinitionPrecondition':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueQuantity',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class ConditionDefinitionQuestionnaire(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    purpose: Literal['diff-diagnosis', 'outcome', 'preadmit']
    reference: fhir_types.Reference
class ConditionDefinitionPlan(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    role: fhir_types.CodeableConcept | None = None
    reference: fhir_types.Reference
class ConditionDefinition(DomainResourceModel):
    resourceType: Literal['ConditionDefinition']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    subtitle: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    severity: fhir_types.CodeableConcept | None = None
    bodySite: fhir_types.CodeableConcept | None = None
    stage: fhir_types.CodeableConcept | None = None
    hasSeverity: StrictBool | None = None
    hasBodySite: StrictBool | None = None
    hasStage: StrictBool | None = None
    definition: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    observation: Annotated[list[ConditionDefinitionObservation], Field(min_length=1)] | None = None
    medication: Annotated[list[ConditionDefinitionMedication], Field(min_length=1)] | None = None
    precondition: Annotated[list[ConditionDefinitionPrecondition], Field(min_length=1)] | None = None
    team: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    questionnaire: Annotated[list[ConditionDefinitionQuestionnaire], Field(min_length=1)] | None = None
    plan: Annotated[list[ConditionDefinitionPlan], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ConditionDefinition':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class ConsentPolicyBasis(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    reference: fhir_types.Reference | None = None
    url: StrictStr | None = None
class ConsentVerification(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    verified: StrictBool
    verificationType: fhir_types.CodeableConcept | None = None
    verifiedBy: fhir_types.Reference | None = None
    verifiedWith: fhir_types.Reference | None = None
    verificationDate: Annotated[list[FHIRDateTime], Field(min_length=1)] | None = None
class ConsentProvisionActor(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    role: fhir_types.CodeableConcept | None = None
    reference: fhir_types.Reference | None = None
class ConsentProvisionData(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    meaning: Literal['authoredby', 'dependents', 'instance', 'related']
    reference: fhir_types.Reference
class ConsentProvision(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
    actor: Annotated[list[ConsentProvisionActor], Field(min_length=1)] | None = None
    action: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    securityLabel: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    purpose: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    documentType: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    resourceType: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    code: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    dataPeriod: fhir_types.Period | None = None
    data: Annotated[list[ConsentProvisionData], Field(min_length=1)] | None = None
    expression: fhir_types.Expression | None = None
    provision: Annotated[list[ConsentProvision], Field(min_length=1)] | None = None
class Consent(DomainResourceModel):
    resourceType: Literal['Consent']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'draft', 'entered-in-error', 'inactive', 'not-done', 'unknown']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    subject: fhir_types.Reference | None = None
    date: FHIRDate | None = None
    period: fhir_types.Period | None = None
    grantor: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    grantee: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    manager: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    controller: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    sourceAttachment: Annotated[list[fhir_types.Attachment], Field(min_length=1)] | None = None
    sourceReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    regulatoryBasis: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    policyBasis: ConsentPolicyBasis | None = None
    policyText: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    verification: Annotated[list[ConsentVerification], Field(min_length=1)] | None = None
    decision: Literal['deny', 'permit'] | None = None
    provision: Annotated[list[ConsentProvision], Field(min_length=1)] | None = None

class ContractContentDefinition(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    subType: fhir_types.CodeableConcept | None = None
    publisher: fhir_types.Reference | None = None
    publicationDate: FHIRDateTime | None = None
    publicationStatus: Literal['amended', 'appended', 'cancelled', 'disputed', 'entered-in-error', 'executable', 'executed', 'negotiable', 'offered', 'policy', 'rejected', 'renewed', 'resolved', 'revoked', 'terminated']
    copyright: StrictStr | None = None
class ContractTermSecurityLabel(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    number: Annotated[list[FHIRUnsignedInt], Field(min_length=1)] | None = None
    classification: fhir_types.Coding
    category: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    control: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
class ContractTermOfferParty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    reference: Annotated[list[fhir_types.Reference], Field(min_length=1)]
    role: fhir_types.CodeableConcept
class ContractTermOfferAnswer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    valueBoolean: StrictBool | None = None
    valueDecimal: FHIRDecimal | None = None
    valueInteger: FHIRInteger | None = None
    valueDate: FHIRDate | None = None
    valueDateTime: FHIRDateTime | None = None
    valueTime: FHIRTime | None = None
    valueString: FHIRString | None = None
    valueUri: StrictStr | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueCoding: fhir_types.Coding | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ContractTermOfferAnswer':
        _present = sum(1 for _f in ('valueBoolean', 'valueDecimal', 'valueInteger', 'valueDate', 'valueDateTime', 'valueTime', 'valueString', 'valueUri', 'valueAttachment', 'valueCoding', 'valueQuantity', 'valueReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class ContractTermOffer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    party: Annotated[list[ContractTermOfferParty], Field(min_length=1)] | None = None
    topic: fhir_types.Reference | None = None
    type: fhir_types.CodeableConcept | None = None
    decision: fhir_types.CodeableConcept | None = None
    decisionMode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    answer: Annotated[list[ContractTermOfferAnswer], Field(min_length=1)] | None = None
    text: FHIRString | None = None
    linkId: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    securityLabelNumber: Annotated[list[FHIRUnsignedInt], Field(min_length=1)] | None = None
class ContractTermAssetContext(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    reference: fhir_types.Reference | None = None
    code: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    text: FHIRString | None = None
class ContractTermAssetValuedItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    entityCodeableConcept: fhir_types.CodeableConcept | None = None
    entityReference: fhir_types.Reference | None = None
    identifier: fhir_types.Identifier | None = None
    effectiveTime: FHIRDateTime | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    points: FHIRDecimal | None = None
    net: fhir_types.Money | None = None
    payment: FHIRString | None = None
    paymentDate: FHIRDateTime | None = None
    responsible: fhir_types.Reference | None = None
    recipient: fhir_types.Reference | None = None
    linkId: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    securityLabelNumber: Annotated[list[FHIRUnsignedInt], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ContractTermAssetValuedItem':
        _present = sum(1 for _f in ('entityCodeableConcept', 'entityReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('entity[x] allows at most one value')
        return self
class ContractTermAsset(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    scope: fhir_types.CodeableConcept | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    typeReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    subtype: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    relationship: fhir_types.Coding | None = None
    context: Annotated[list[ContractTermAssetContext], Field(min_length=1)] | None = None
    condition: FHIRString | None = None
    periodType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    period: Annotated[list[fhir_types.Period], Field(min_length=1)] | None = None
    usePeriod: Annotated[list[fhir_types.Period], Field(min_length=1)] | None = None
    text: FHIRString | None = None
    linkId: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    answer: Annotated[list[ContractTermOfferAnswer], Field(min_length=1)] | None = None
    securityLabelNumber: Annotated[list[FHIRUnsignedInt], Field(min_length=1)] | None = None
    valuedItem: Annotated[list[ContractTermAssetValuedItem], Field(min_length=1)] | None = None
class ContractTermActionSubject(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    reference: Annotated[list[fhir_types.Reference], Field(min_length=1)]
    role: fhir_types.CodeableConcept | None = None
class ContractTermAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    doNotPerform: StrictBool | None = None
    type: fhir_types.CodeableConcept
    subject: Annotated[list[ContractTermActionSubject], Field(min_length=1)] | None = None
    intent: fhir_types.CodeableConcept
    linkId: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    status: fhir_types.CodeableConcept
    context: fhir_types.Reference | None = None
    contextLinkId: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrencePeriod: fhir_types.Period | None = None
    occurrenceTiming: fhir_types.Timing | None = None
    requester: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    requesterLinkId: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    performerType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    performerRole: fhir_types.CodeableConcept | None = None
    performer: fhir_types.Reference | None = None
    performerLinkId: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    reasonLinkId: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    securityLabelNumber: Annotated[list[FHIRUnsignedInt], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ContractTermAction':
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrencePeriod', 'occurrenceTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurrence[x] allows at most one value')
        return self
class ContractTerm(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: fhir_types.Identifier | None = None
    issued: FHIRDateTime | None = None
    applies: fhir_types.Period | None = None
    topicCodeableConcept: fhir_types.CodeableConcept | None = None
    topicReference: fhir_types.Reference | None = None
    type: fhir_types.CodeableConcept | None = None
    subType: fhir_types.CodeableConcept | None = None
    text: FHIRString | None = None
    securityLabel: Annotated[list[ContractTermSecurityLabel], Field(min_length=1)] | None = None
    offer: ContractTermOffer
    asset: Annotated[list[ContractTermAsset], Field(min_length=1)] | None = None
    action: Annotated[list[ContractTermAction], Field(min_length=1)] | None = None
    group: Annotated[list[ContractTerm], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ContractTerm':
        _present = sum(1 for _f in ('topicCodeableConcept', 'topicReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('topic[x] allows at most one value')
        return self
class ContractSigner(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.Coding
    party: fhir_types.Reference
    signature: Annotated[list[fhir_types.Signature], Field(min_length=1)]
class ContractFriendly(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    contentAttachment: fhir_types.Attachment | None = None
    contentReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ContractFriendly':
        _present = sum(1 for _f in ('contentAttachment', 'contentReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('content[x] requires exactly one value')
        return self
class ContractLegal(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    contentAttachment: fhir_types.Attachment | None = None
    contentReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ContractLegal':
        _present = sum(1 for _f in ('contentAttachment', 'contentReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('content[x] requires exactly one value')
        return self
class ContractRule(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    contentAttachment: fhir_types.Attachment | None = None
    contentReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ContractRule':
        _present = sum(1 for _f in ('contentAttachment', 'contentReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('content[x] requires exactly one value')
        return self
class Contract(DomainResourceModel):
    resourceType: Literal['Contract']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    url: StrictStr | None = None
    version: FHIRString | None = None
    status: Literal['amended', 'appended', 'cancelled', 'disputed', 'entered-in-error', 'executable', 'executed', 'negotiable', 'offered', 'policy', 'rejected', 'renewed', 'resolved', 'revoked', 'terminated'] | None = None
    legalState: fhir_types.CodeableConcept | None = None
    instantiatesCanonical: fhir_types.Reference | None = None
    instantiatesUri: StrictStr | None = None
    contentDerivative: fhir_types.CodeableConcept | None = None
    issued: FHIRDateTime | None = None
    applies: fhir_types.Period | None = None
    expirationType: fhir_types.CodeableConcept | None = None
    subject: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    authority: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    domain: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    site: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    subtitle: FHIRString | None = None
    alias: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    author: fhir_types.Reference | None = None
    scope: fhir_types.CodeableConcept | None = None
    topicCodeableConcept: fhir_types.CodeableConcept | None = None
    topicReference: fhir_types.Reference | None = None
    type: fhir_types.CodeableConcept | None = None
    subType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    contentDefinition: ContractContentDefinition | None = None
    term: Annotated[list[ContractTerm], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    relevantHistory: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    signer: Annotated[list[ContractSigner], Field(min_length=1)] | None = None
    friendly: Annotated[list[ContractFriendly], Field(min_length=1)] | None = None
    legal: Annotated[list[ContractLegal], Field(min_length=1)] | None = None
    rule: Annotated[list[ContractRule], Field(min_length=1)] | None = None
    legallyBindingAttachment: fhir_types.Attachment | None = None
    legallyBindingReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Contract':
        _present = sum(1 for _f in ('topicCodeableConcept', 'topicReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('topic[x] allows at most one value')
        _present = sum(1 for _f in ('legallyBindingAttachment', 'legallyBindingReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('legallyBinding[x] allows at most one value')
        return self

class CoveragePaymentBy(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    party: fhir_types.Reference
    responsibility: FHIRString | None = None
class CoverageClass(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    value: fhir_types.Identifier
    name: FHIRString | None = None
class CoverageCostToBeneficiaryException(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    period: fhir_types.Period | None = None
class CoverageCostToBeneficiary(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    network: fhir_types.CodeableConcept | None = None
    unit: fhir_types.CodeableConcept | None = None
    term: fhir_types.CodeableConcept | None = None
    valueQuantity: fhir_types.SimpleQuantity | None = None
    valueMoney: fhir_types.Money | None = None
    exception: Annotated[list[CoverageCostToBeneficiaryException], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CoverageCostToBeneficiary':
        _present = sum(1 for _f in ('valueQuantity', 'valueMoney',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class Coverage(DomainResourceModel):
    resourceType: Literal['Coverage']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    kind: Literal['insurance', 'other', 'self-pay']
    paymentBy: Annotated[list[CoveragePaymentBy], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    policyHolder: fhir_types.Reference | None = None
    subscriber: fhir_types.Reference | None = None
    subscriberId: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    beneficiary: fhir_types.Reference
    dependent: FHIRString | None = None
    relationship: fhir_types.CodeableConcept | None = None
    period: fhir_types.Period | None = None
    insurer: fhir_types.Reference | None = None
    class_: Annotated[list[CoverageClass], Field(min_length=1)] | None = Field(default=None, alias='class')
    order: FHIRPositiveInt | None = None
    network: FHIRString | None = None
    costToBeneficiary: Annotated[list[CoverageCostToBeneficiary], Field(min_length=1)] | None = None
    subrogation: StrictBool | None = None
    contract: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    insurancePlan: fhir_types.Reference | None = None

class CoverageEligibilityRequestEvent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    whenDateTime: FHIRDateTime | None = None
    whenPeriod: fhir_types.Period | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CoverageEligibilityRequestEvent':
        _present = sum(1 for _f in ('whenDateTime', 'whenPeriod',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('when[x] requires exactly one value')
        return self
class CoverageEligibilityRequestSupportingInfo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    information: fhir_types.Reference
    appliesToAll: StrictBool | None = None
class CoverageEligibilityRequestInsurance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    focal: StrictBool | None = None
    coverage: fhir_types.Reference
    businessArrangement: FHIRString | None = None
class CoverageEligibilityRequestItemDiagnosis(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    diagnosisCodeableConcept: fhir_types.CodeableConcept | None = None
    diagnosisReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CoverageEligibilityRequestItemDiagnosis':
        _present = sum(1 for _f in ('diagnosisCodeableConcept', 'diagnosisReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('diagnosis[x] allows at most one value')
        return self
class CoverageEligibilityRequestItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    supportingInfoSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept | None = None
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    provider: fhir_types.Reference | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    facility: fhir_types.Reference | None = None
    diagnosis: Annotated[list[CoverageEligibilityRequestItemDiagnosis], Field(min_length=1)] | None = None
    detail: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class CoverageEligibilityRequest(DomainResourceModel):
    resourceType: Literal['CoverageEligibilityRequest']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    priority: fhir_types.CodeableConcept | None = None
    purpose: Annotated[list[Literal['auth-requirements', 'benefits', 'discovery', 'validation']], Field(min_length=1)]
    patient: fhir_types.Reference
    event: Annotated[list[CoverageEligibilityRequestEvent], Field(min_length=1)] | None = None
    servicedDate: FHIRDate | None = None
    servicedPeriod: fhir_types.Period | None = None
    created: FHIRDateTime
    enterer: fhir_types.Reference | None = None
    provider: fhir_types.Reference | None = None
    insurer: fhir_types.Reference
    facility: fhir_types.Reference | None = None
    supportingInfo: Annotated[list[CoverageEligibilityRequestSupportingInfo], Field(min_length=1)] | None = None
    insurance: Annotated[list[CoverageEligibilityRequestInsurance], Field(min_length=1)] | None = None
    item: Annotated[list[CoverageEligibilityRequestItem], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CoverageEligibilityRequest':
        _present = sum(1 for _f in ('servicedDate', 'servicedPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('serviced[x] allows at most one value')
        return self

class CoverageEligibilityResponseEvent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    whenDateTime: FHIRDateTime | None = None
    whenPeriod: fhir_types.Period | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CoverageEligibilityResponseEvent':
        _present = sum(1 for _f in ('whenDateTime', 'whenPeriod',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('when[x] requires exactly one value')
        return self
class CoverageEligibilityResponseInsuranceItemBenefit(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    allowedUnsignedInt: FHIRUnsignedInt | None = None
    allowedString: FHIRString | None = None
    allowedMoney: fhir_types.Money | None = None
    usedUnsignedInt: FHIRUnsignedInt | None = None
    usedString: FHIRString | None = None
    usedMoney: fhir_types.Money | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CoverageEligibilityResponseInsuranceItemBenefit':
        _present = sum(1 for _f in ('allowedUnsignedInt', 'allowedString', 'allowedMoney',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('allowed[x] allows at most one value')
        _present = sum(1 for _f in ('usedUnsignedInt', 'usedString', 'usedMoney',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('used[x] allows at most one value')
        return self
class CoverageEligibilityResponseInsuranceItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept | None = None
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    provider: fhir_types.Reference | None = None
    excluded: StrictBool | None = None
    name: FHIRString | None = None
    description: FHIRString | None = None
    network: fhir_types.CodeableConcept | None = None
    unit: fhir_types.CodeableConcept | None = None
    term: fhir_types.CodeableConcept | None = None
    benefit: Annotated[list[CoverageEligibilityResponseInsuranceItemBenefit], Field(min_length=1)] | None = None
    authorizationRequired: StrictBool | None = None
    authorizationSupporting: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    authorizationUrl: StrictStr | None = None
class CoverageEligibilityResponseInsurance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    coverage: fhir_types.Reference
    inforce: StrictBool | None = None
    benefitPeriod: fhir_types.Period | None = None
    item: Annotated[list[CoverageEligibilityResponseInsuranceItem], Field(min_length=1)] | None = None
class CoverageEligibilityResponseError(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    expression: Annotated[list[FHIRString], Field(min_length=1)] | None = None
class CoverageEligibilityResponse(DomainResourceModel):
    resourceType: Literal['CoverageEligibilityResponse']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    purpose: Annotated[list[Literal['auth-requirements', 'benefits', 'discovery', 'validation']], Field(min_length=1)]
    patient: fhir_types.Reference
    event: Annotated[list[CoverageEligibilityResponseEvent], Field(min_length=1)] | None = None
    servicedDate: FHIRDate | None = None
    servicedPeriod: fhir_types.Period | None = None
    created: FHIRDateTime
    requestor: fhir_types.Reference | None = None
    request: fhir_types.Reference
    outcome: Literal['complete', 'error', 'partial', 'queued']
    disposition: FHIRString | None = None
    insurer: fhir_types.Reference
    insurance: Annotated[list[CoverageEligibilityResponseInsurance], Field(min_length=1)] | None = None
    preAuthRef: FHIRString | None = None
    form: fhir_types.CodeableConcept | None = None
    error: Annotated[list[CoverageEligibilityResponseError], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CoverageEligibilityResponse':
        _present = sum(1 for _f in ('servicedDate', 'servicedPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('serviced[x] allows at most one value')
        return self

class DetectedIssueEvidence(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    detail: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class DetectedIssueMitigation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    action: fhir_types.CodeableConcept
    date: FHIRDateTime | None = None
    author: fhir_types.Reference | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
class DetectedIssue(DomainResourceModel):
    resourceType: Literal['DetectedIssue']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['entered-in-error', 'final', 'mitigated', 'preliminary']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    severity: Literal['high', 'low', 'moderate'] | None = None
    subject: fhir_types.Reference | None = None
    encounter: fhir_types.Reference | None = None
    identifiedDateTime: FHIRDateTime | None = None
    identifiedPeriod: fhir_types.Period | None = None
    author: fhir_types.Reference | None = None
    implicated: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    evidence: Annotated[list[DetectedIssueEvidence], Field(min_length=1)] | None = None
    detail: StrictStr | None = None
    reference: StrictStr | None = None
    mitigation: Annotated[list[DetectedIssueMitigation], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'DetectedIssue':
        _present = sum(1 for _f in ('identifiedDateTime', 'identifiedPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('identified[x] allows at most one value')
        return self

class DeviceUdiCarrier(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    deviceIdentifier: FHIRString
    issuer: StrictStr
    jurisdiction: StrictStr | None = None
    carrierAIDC: StrictStr | None = None
    carrierHRF: FHIRString | None = None
    entryType: Literal['barcode', 'card', 'electronic-transmission', 'manual', 'rfid', 'self-reported', 'unknown'] | None = None
class DeviceName(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    value: FHIRString
    type: Literal['patient-reported-name', 'registered-name', 'user-friendly-name']
    display: StrictBool | None = None
class DeviceVersion(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    component: fhir_types.Identifier | None = None
    installDate: FHIRDateTime | None = None
    value: FHIRString
class DeviceConformsTo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept | None = None
    specification: fhir_types.CodeableConcept
    version: FHIRString | None = None
class DeviceProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueQuantity: fhir_types.Quantity | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueString: FHIRString | None = None
    valueBoolean: StrictBool | None = None
    valueInteger: FHIRInteger | None = None
    valueRange: fhir_types.Range | None = None
    valueAttachment: fhir_types.Attachment | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'DeviceProperty':
        _present = sum(1 for _f in ('valueQuantity', 'valueCodeableConcept', 'valueString', 'valueBoolean', 'valueInteger', 'valueRange', 'valueAttachment',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class Device(DomainResourceModel):
    resourceType: Literal['Device']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    displayName: FHIRString | None = None
    definition: fhir_types.CodeableReference | None = None
    udiCarrier: Annotated[list[DeviceUdiCarrier], Field(min_length=1)] | None = None
    status: Literal['active', 'entered-in-error', 'inactive'] | None = None
    availabilityStatus: fhir_types.CodeableConcept | None = None
    biologicalSourceEvent: fhir_types.Identifier | None = None
    manufacturer: FHIRString | None = None
    manufactureDate: FHIRDateTime | None = None
    expirationDate: FHIRDateTime | None = None
    lotNumber: FHIRString | None = None
    serialNumber: FHIRString | None = None
    name: Annotated[list[DeviceName], Field(min_length=1)] | None = None
    modelNumber: FHIRString | None = None
    partNumber: FHIRString | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    version: Annotated[list[DeviceVersion], Field(min_length=1)] | None = None
    conformsTo: Annotated[list[DeviceConformsTo], Field(min_length=1)] | None = None
    property: Annotated[list[DeviceProperty], Field(min_length=1)] | None = None
    mode: fhir_types.CodeableConcept | None = None
    cycle: fhir_types.Count | None = None
    duration: fhir_types.Duration | None = None
    owner: fhir_types.Reference | None = None
    contact: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    url: StrictStr | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    gateway: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    safety: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    parent: fhir_types.Reference | None = None

class DeviceAssociationOperation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    status: fhir_types.CodeableConcept
    operator: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
class DeviceAssociation(DomainResourceModel):
    resourceType: Literal['DeviceAssociation']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    device: fhir_types.Reference
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    status: fhir_types.CodeableConcept
    statusReason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    subject: fhir_types.Reference | None = None
    bodyStructure: fhir_types.Reference | None = None
    period: fhir_types.Period | None = None
    operation: Annotated[list[DeviceAssociationOperation], Field(min_length=1)] | None = None

class DeviceDefinitionUdiDeviceIdentifierMarketDistribution(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    marketPeriod: fhir_types.Period
    subJurisdiction: StrictStr
class DeviceDefinitionUdiDeviceIdentifier(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    deviceIdentifier: FHIRString
    issuer: StrictStr
    jurisdiction: StrictStr
    marketDistribution: Annotated[list[DeviceDefinitionUdiDeviceIdentifierMarketDistribution], Field(min_length=1)] | None = None
class DeviceDefinitionRegulatoryIdentifier(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['basic', 'license', 'master']
    deviceIdentifier: FHIRString
    issuer: StrictStr
    jurisdiction: StrictStr
class DeviceDefinitionDeviceName(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    type: Literal['patient-reported-name', 'registered-name', 'user-friendly-name']
class DeviceDefinitionClassification(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    justification: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
class DeviceDefinitionConformsTo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept | None = None
    specification: fhir_types.CodeableConcept
    version: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    source: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
class DeviceDefinitionHasPart(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    reference: fhir_types.Reference
    count: FHIRInteger | None = None
class DeviceDefinitionPackagingDistributor(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    organizationReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class DeviceDefinitionPackaging(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: fhir_types.Identifier | None = None
    type: fhir_types.CodeableConcept | None = None
    count: FHIRInteger | None = None
    distributor: Annotated[list[DeviceDefinitionPackagingDistributor], Field(min_length=1)] | None = None
    udiDeviceIdentifier: Annotated[list[DeviceDefinitionUdiDeviceIdentifier], Field(min_length=1)] | None = None
    packaging: Annotated[list[DeviceDefinitionPackaging], Field(min_length=1)] | None = None
class DeviceDefinitionVersion(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    component: fhir_types.Identifier | None = None
    value: FHIRString
class DeviceDefinitionProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueQuantity: fhir_types.Quantity | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueString: FHIRString | None = None
    valueBoolean: StrictBool | None = None
    valueInteger: FHIRInteger | None = None
    valueRange: fhir_types.Range | None = None
    valueAttachment: fhir_types.Attachment | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'DeviceDefinitionProperty':
        _present = sum(1 for _f in ('valueQuantity', 'valueCodeableConcept', 'valueString', 'valueBoolean', 'valueInteger', 'valueRange', 'valueAttachment',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class DeviceDefinitionLink(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    relation: fhir_types.Coding
    relatedDevice: fhir_types.CodeableReference
class DeviceDefinitionMaterial(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    substance: fhir_types.CodeableConcept
    alternate: StrictBool | None = None
    allergenicIndicator: StrictBool | None = None
class DeviceDefinitionGuideline(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    usageInstruction: StrictStr | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    indication: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    contraindication: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    warning: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    intendedUse: FHIRString | None = None
class DeviceDefinitionCorrectiveAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    recall: StrictBool
    scope: Literal['lot-numbers', 'model', 'serial-numbers'] | None = None
    period: fhir_types.Period
class DeviceDefinitionChargeItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    chargeItemCode: fhir_types.CodeableReference
    count: fhir_types.Quantity
    effectivePeriod: fhir_types.Period | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
class DeviceDefinition(DomainResourceModel):
    resourceType: Literal['DeviceDefinition']
    description: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    udiDeviceIdentifier: Annotated[list[DeviceDefinitionUdiDeviceIdentifier], Field(min_length=1)] | None = None
    regulatoryIdentifier: Annotated[list[DeviceDefinitionRegulatoryIdentifier], Field(min_length=1)] | None = None
    partNumber: FHIRString | None = None
    manufacturer: fhir_types.Reference | None = None
    deviceName: Annotated[list[DeviceDefinitionDeviceName], Field(min_length=1)] | None = None
    modelNumber: FHIRString | None = None
    classification: Annotated[list[DeviceDefinitionClassification], Field(min_length=1)] | None = None
    conformsTo: Annotated[list[DeviceDefinitionConformsTo], Field(min_length=1)] | None = None
    hasPart: Annotated[list[DeviceDefinitionHasPart], Field(min_length=1)] | None = None
    packaging: Annotated[list[DeviceDefinitionPackaging], Field(min_length=1)] | None = None
    version: Annotated[list[DeviceDefinitionVersion], Field(min_length=1)] | None = None
    safety: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    shelfLifeStorage: Annotated[list[fhir_types.ProductShelfLife], Field(min_length=1)] | None = None
    languageCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    property: Annotated[list[DeviceDefinitionProperty], Field(min_length=1)] | None = None
    owner: fhir_types.Reference | None = None
    contact: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    link: Annotated[list[DeviceDefinitionLink], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    material: Annotated[list[DeviceDefinitionMaterial], Field(min_length=1)] | None = None
    productionIdentifierInUDI: Annotated[list[Literal['biological-source', 'expiration-date', 'lot-number', 'manufactured-date', 'serial-number', 'software-version']], Field(min_length=1)] | None = None
    guideline: DeviceDefinitionGuideline | None = None
    correctiveAction: DeviceDefinitionCorrectiveAction | None = None
    chargeItem: Annotated[list[DeviceDefinitionChargeItem], Field(min_length=1)] | None = None

class DeviceDispensePerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class DeviceDispense(DomainResourceModel):
    resourceType: Literal['DeviceDispense']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['cancelled', 'completed', 'declined', 'entered-in-error', 'in-progress', 'on-hold', 'preparation', 'stopped', 'unknown']
    statusReason: fhir_types.CodeableReference | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    device: fhir_types.CodeableReference
    subject: fhir_types.Reference
    receiver: fhir_types.Reference | None = None
    encounter: fhir_types.Reference | None = None
    supportingInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    performer: Annotated[list[DeviceDispensePerformer], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    type: fhir_types.CodeableConcept | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    preparedDate: FHIRDateTime | None = None
    whenHandedOver: FHIRDateTime | None = None
    destination: fhir_types.Reference | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    usageInstruction: StrictStr | None = None
    eventHistory: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class DeviceMetricCalibration(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['gain', 'offset', 'two-point', 'unspecified'] | None = None
    state: Literal['calibrated', 'calibration-required', 'not-calibrated', 'unspecified'] | None = None
    time: FHIRInstant | None = None
class DeviceMetric(DomainResourceModel):
    resourceType: Literal['DeviceMetric']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    unit: fhir_types.CodeableConcept | None = None
    device: fhir_types.Reference
    operationalStatus: Literal['entered-in-error', 'off', 'on', 'standby'] | None = None
    color: FHIRCode | None = None
    category: Literal['calculation', 'measurement', 'setting', 'unspecified']
    measurementFrequency: fhir_types.Quantity | None = None
    calibration: Annotated[list[DeviceMetricCalibration], Field(min_length=1)] | None = None

class DeviceRequestParameter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    valueBoolean: StrictBool | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'DeviceRequestParameter':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueQuantity', 'valueRange', 'valueBoolean',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class DeviceRequest(DomainResourceModel):
    resourceType: Literal['DeviceRequest']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiatesUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    replaces: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    groupIdentifier: fhir_types.Identifier | None = None
    status: Literal['active', 'completed', 'draft', 'entered-in-error', 'on-hold', 'revoked', 'unknown'] | None = None
    intent: Literal['directive', 'filler-order', 'instance-order', 'option', 'order', 'original-order', 'plan', 'proposal', 'reflex-order']
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    doNotPerform: StrictBool | None = None
    code: fhir_types.CodeableReference
    quantity: FHIRInteger | None = None
    parameter: Annotated[list[DeviceRequestParameter], Field(min_length=1)] | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrencePeriod: fhir_types.Period | None = None
    occurrenceTiming: fhir_types.Timing | None = None
    authoredOn: FHIRDateTime | None = None
    requester: fhir_types.Reference | None = None
    performer: fhir_types.CodeableReference | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    asNeeded: StrictBool | None = None
    asNeededFor: fhir_types.CodeableConcept | None = None
    insurance: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    relevantHistory: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'DeviceRequest':
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrencePeriod', 'occurrenceTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurrence[x] allows at most one value')
        return self

class DeviceUsageAdherence(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    reason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)]
class DeviceUsage(DomainResourceModel):
    resourceType: Literal['DeviceUsage']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['active', 'completed', 'entered-in-error', 'intended', 'not-done', 'on-hold', 'stopped']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    patient: fhir_types.Reference
    derivedFrom: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    context: fhir_types.Reference | None = None
    timingTiming: fhir_types.Timing | None = None
    timingPeriod: fhir_types.Period | None = None
    timingDateTime: FHIRDateTime | None = None
    dateAsserted: FHIRDateTime | None = None
    usageStatus: fhir_types.CodeableConcept | None = None
    usageReason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    adherence: DeviceUsageAdherence | None = None
    informationSource: fhir_types.Reference | None = None
    device: fhir_types.CodeableReference
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    bodySite: fhir_types.CodeableReference | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'DeviceUsage':
        _present = sum(1 for _f in ('timingTiming', 'timingPeriod', 'timingDateTime',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('timing[x] allows at most one value')
        return self

class DiagnosticReportSupportingInfo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    reference: fhir_types.Reference
class DiagnosticReportMedia(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    comment: FHIRString | None = None
    link: fhir_types.Reference
class DiagnosticReport(DomainResourceModel):
    resourceType: Literal['DiagnosticReport']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['amended', 'appended', 'cancelled', 'corrected', 'entered-in-error', 'final', 'modified', 'partial', 'preliminary', 'registered', 'unknown']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    subject: fhir_types.Reference | None = None
    encounter: fhir_types.Reference | None = None
    effectiveDateTime: FHIRDateTime | None = None
    effectivePeriod: fhir_types.Period | None = None
    issued: FHIRInstant | None = None
    performer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    resultsInterpreter: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    specimen: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    result: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    study: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[DiagnosticReportSupportingInfo], Field(min_length=1)] | None = None
    media: Annotated[list[DiagnosticReportMedia], Field(min_length=1)] | None = None
    composition: fhir_types.Reference | None = None
    conclusion: StrictStr | None = None
    conclusionCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    presentedForm: Annotated[list[fhir_types.Attachment], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'DiagnosticReport':
        _present = sum(1 for _f in ('effectiveDateTime', 'effectivePeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('effective[x] allows at most one value')
        return self

class DocumentReferenceAttester(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    mode: fhir_types.CodeableConcept
    time: FHIRDateTime | None = None
    party: fhir_types.Reference | None = None
class DocumentReferenceRelatesTo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    target: fhir_types.Reference
class DocumentReferenceContentProfile(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    valueCoding: fhir_types.Coding | None = None
    valueUri: StrictStr | None = None
    valueCanonical: StrictStr | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'DocumentReferenceContentProfile':
        _present = sum(1 for _f in ('valueCoding', 'valueUri', 'valueCanonical',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class DocumentReferenceContent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    attachment: fhir_types.Attachment
    profile: Annotated[list[DocumentReferenceContentProfile], Field(min_length=1)] | None = None
class DocumentReference(DomainResourceModel):
    resourceType: Literal['DocumentReference']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['current', 'entered-in-error', 'superseded']
    docStatus: Literal['amended', 'appended', 'cancelled', 'corrected', 'deprecated', 'entered-in-error', 'final', 'partial', 'preliminary', 'registered', 'unknown'] | None = None
    modality: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    subject: fhir_types.Reference | None = None
    context: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    event: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    bodySite: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    facilityType: fhir_types.CodeableConcept | None = None
    practiceSetting: fhir_types.CodeableConcept | None = None
    period: fhir_types.Period | None = None
    date: FHIRInstant | None = None
    author: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    attester: Annotated[list[DocumentReferenceAttester], Field(min_length=1)] | None = None
    custodian: fhir_types.Reference | None = None
    relatesTo: Annotated[list[DocumentReferenceRelatesTo], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    securityLabel: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    content: Annotated[list[DocumentReferenceContent], Field(min_length=1)]

class EncounterParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
    actor: fhir_types.Reference | None = None
class EncounterReason(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    use: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    value: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
class EncounterDiagnosis(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    condition: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    use: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class EncounterAdmission(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    preAdmissionIdentifier: fhir_types.Identifier | None = None
    origin: fhir_types.Reference | None = None
    admitSource: fhir_types.CodeableConcept | None = None
    reAdmission: fhir_types.CodeableConcept | None = None
    destination: fhir_types.Reference | None = None
    dischargeDisposition: fhir_types.CodeableConcept | None = None
class EncounterLocation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    location: fhir_types.Reference
    status: Literal['active', 'completed', 'planned', 'reserved'] | None = None
    form: fhir_types.CodeableConcept | None = None
    period: fhir_types.Period | None = None
class Encounter(DomainResourceModel):
    resourceType: Literal['Encounter']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['cancelled', 'completed', 'discharged', 'discontinued', 'entered-in-error', 'in-progress', 'on-hold', 'planned', 'unknown']
    class_: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = Field(default=None, alias='class')
    priority: fhir_types.CodeableConcept | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    serviceType: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    subject: fhir_types.Reference | None = None
    subjectStatus: fhir_types.CodeableConcept | None = None
    episodeOfCare: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    careTeam: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: fhir_types.Reference | None = None
    serviceProvider: fhir_types.Reference | None = None
    participant: Annotated[list[EncounterParticipant], Field(min_length=1)] | None = None
    appointment: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    virtualService: Annotated[list[fhir_types.VirtualServiceDetail], Field(min_length=1)] | None = None
    actualPeriod: fhir_types.Period | None = None
    plannedStartDate: FHIRDateTime | None = None
    plannedEndDate: FHIRDateTime | None = None
    length: fhir_types.Duration | None = None
    reason: Annotated[list[EncounterReason], Field(min_length=1)] | None = None
    diagnosis: Annotated[list[EncounterDiagnosis], Field(min_length=1)] | None = None
    account: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    dietPreference: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    specialArrangement: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    specialCourtesy: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    admission: EncounterAdmission | None = None
    location: Annotated[list[EncounterLocation], Field(min_length=1)] | None = None

class EncounterHistoryLocation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    location: fhir_types.Reference
    form: fhir_types.CodeableConcept | None = None
class EncounterHistory(DomainResourceModel):
    resourceType: Literal['EncounterHistory']
    encounter: fhir_types.Reference | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['cancelled', 'completed', 'discharged', 'discontinued', 'entered-in-error', 'in-progress', 'on-hold', 'planned', 'unknown']
    class_: fhir_types.CodeableConcept = Field(alias='class')
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    serviceType: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    subject: fhir_types.Reference | None = None
    subjectStatus: fhir_types.CodeableConcept | None = None
    actualPeriod: fhir_types.Period | None = None
    plannedStartDate: FHIRDateTime | None = None
    plannedEndDate: FHIRDateTime | None = None
    length: fhir_types.Duration | None = None
    location: Annotated[list[EncounterHistoryLocation], Field(min_length=1)] | None = None

class EndpointPayload(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    mimeType: Annotated[list[FHIRCode], Field(min_length=1)] | None = None
class Endpoint(DomainResourceModel):
    resourceType: Literal['Endpoint']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'entered-in-error', 'error', 'off', 'suspended']
    connectionType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)]
    name: FHIRString | None = None
    description: FHIRString | None = None
    environmentType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    managingOrganization: fhir_types.Reference | None = None
    contact: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
    payload: Annotated[list[EndpointPayload], Field(min_length=1)] | None = None
    address: StrictStr
    header: Annotated[list[FHIRString], Field(min_length=1)] | None = None

class EnrollmentRequest(DomainResourceModel):
    resourceType: Literal['EnrollmentRequest']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error'] | None = None
    created: FHIRDateTime | None = None
    insurer: fhir_types.Reference | None = None
    provider: fhir_types.Reference | None = None
    candidate: fhir_types.Reference | None = None
    coverage: fhir_types.Reference | None = None

class EnrollmentResponse(DomainResourceModel):
    resourceType: Literal['EnrollmentResponse']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error'] | None = None
    request: fhir_types.Reference | None = None
    outcome: Literal['complete', 'error', 'partial', 'queued'] | None = None
    disposition: FHIRString | None = None
    created: FHIRDateTime | None = None
    organization: fhir_types.Reference | None = None
    requestProvider: fhir_types.Reference | None = None

class EpisodeOfCareStatusHistory(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'entered-in-error', 'finished', 'onhold', 'planned', 'waitlist']
    period: fhir_types.Period
class EpisodeOfCareReason(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    use: fhir_types.CodeableConcept | None = None
    value: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
class EpisodeOfCareDiagnosis(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    condition: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    use: fhir_types.CodeableConcept | None = None
class EpisodeOfCare(DomainResourceModel):
    resourceType: Literal['EpisodeOfCare']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'entered-in-error', 'finished', 'onhold', 'planned', 'waitlist']
    statusHistory: Annotated[list[EpisodeOfCareStatusHistory], Field(min_length=1)] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reason: Annotated[list[EpisodeOfCareReason], Field(min_length=1)] | None = None
    diagnosis: Annotated[list[EpisodeOfCareDiagnosis], Field(min_length=1)] | None = None
    patient: fhir_types.Reference
    managingOrganization: fhir_types.Reference | None = None
    period: fhir_types.Period | None = None
    referralRequest: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    careManager: fhir_types.Reference | None = None
    careTeam: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    account: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class EventDefinition(DomainResourceModel):
    resourceType: Literal['EventDefinition']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    subtitle: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    subjectCodeableConcept: fhir_types.CodeableConcept | None = None
    subjectReference: fhir_types.Reference | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    usage: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    topic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    trigger: Annotated[list[fhir_types.TriggerDefinition], Field(min_length=1)]

    @model_validator(mode='after')
    def _check_choices(self) -> 'EventDefinition':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        _present = sum(1 for _f in ('subjectCodeableConcept', 'subjectReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('subject[x] allows at most one value')
        return self

class EvidenceVariableDefinition(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    variableRole: fhir_types.CodeableConcept
    observed: fhir_types.Reference | None = None
    intended: fhir_types.Reference | None = None
    directnessMatch: fhir_types.CodeableConcept | None = None
class EvidenceStatisticSampleSize(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    numberOfStudies: FHIRUnsignedInt | None = None
    numberOfParticipants: FHIRUnsignedInt | None = None
    knownDataCount: FHIRUnsignedInt | None = None
class EvidenceStatisticAttributeEstimate(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    quantity: fhir_types.Quantity | None = None
    level: FHIRDecimal | None = None
    range: fhir_types.Range | None = None
    attributeEstimate: Annotated[list[EvidenceStatisticAttributeEstimate], Field(min_length=1)] | None = None
class EvidenceStatisticModelCharacteristicVariable(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    variableDefinition: fhir_types.Reference
    handling: Literal['continuous', 'dichotomous', 'ordinal', 'polychotomous'] | None = None
    valueCategory: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    valueQuantity: Annotated[list[fhir_types.Quantity], Field(min_length=1)] | None = None
    valueRange: Annotated[list[fhir_types.Range], Field(min_length=1)] | None = None
class EvidenceStatisticModelCharacteristic(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    value: fhir_types.SimpleQuantity | None = None
    variable: Annotated[list[EvidenceStatisticModelCharacteristicVariable], Field(min_length=1)] | None = None
    attributeEstimate: Annotated[list[EvidenceStatisticAttributeEstimate], Field(min_length=1)] | None = None
class EvidenceStatistic(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    statisticType: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    quantity: fhir_types.Quantity | None = None
    numberOfEvents: FHIRUnsignedInt | None = None
    numberAffected: FHIRUnsignedInt | None = None
    sampleSize: EvidenceStatisticSampleSize | None = None
    attributeEstimate: Annotated[list[EvidenceStatisticAttributeEstimate], Field(min_length=1)] | None = None
    modelCharacteristic: Annotated[list[EvidenceStatisticModelCharacteristic], Field(min_length=1)] | None = None
class EvidenceCertainty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    rating: fhir_types.CodeableConcept | None = None
    rater: FHIRString | None = None
    subcomponent: Annotated[list[EvidenceCertainty], Field(min_length=1)] | None = None
class Evidence(DomainResourceModel):
    resourceType: Literal['Evidence']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    citeAsReference: fhir_types.Reference | None = None
    citeAsMarkdown: StrictStr | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    assertion: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    variableDefinition: Annotated[list[EvidenceVariableDefinition], Field(min_length=1)]
    synthesisType: fhir_types.CodeableConcept | None = None
    studyDesign: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    statistic: Annotated[list[EvidenceStatistic], Field(min_length=1)] | None = None
    certainty: Annotated[list[EvidenceCertainty], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Evidence':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        _present = sum(1 for _f in ('citeAsReference', 'citeAsMarkdown',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('citeAs[x] allows at most one value')
        return self

class EvidenceReportSubjectCharacteristic(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    valueReference: fhir_types.Reference | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueBoolean: StrictBool | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    exclude: StrictBool | None = None
    period: fhir_types.Period | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'EvidenceReportSubjectCharacteristic':
        _present = sum(1 for _f in ('valueReference', 'valueCodeableConcept', 'valueBoolean', 'valueQuantity', 'valueRange',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class EvidenceReportSubject(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    characteristic: Annotated[list[EvidenceReportSubjectCharacteristic], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
class EvidenceReportRelatesToTarget(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    url: StrictStr | None = None
    identifier: fhir_types.Identifier | None = None
    display: StrictStr | None = None
    resource: fhir_types.Reference | None = None
class EvidenceReportRelatesTo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: Literal['amendedWith', 'amends', 'appendedWith', 'appends', 'replacedWith', 'replaces', 'transformedWith', 'transforms']
    target: EvidenceReportRelatesToTarget
class EvidenceReportSection(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    title: FHIRString | None = None
    focus: fhir_types.CodeableConcept | None = None
    focusReference: fhir_types.Reference | None = None
    author: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    text: fhir_types.Narrative | None = None
    mode: Literal['changes', 'snapshot', 'working'] | None = None
    orderedBy: fhir_types.CodeableConcept | None = None
    entryClassifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    entryReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    entryQuantity: Annotated[list[fhir_types.Quantity], Field(min_length=1)] | None = None
    emptyReason: fhir_types.CodeableConcept | None = None
    section: Annotated[list[EvidenceReportSection], Field(min_length=1)] | None = None
class EvidenceReport(DomainResourceModel):
    resourceType: Literal['EvidenceReport']
    url: StrictStr | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    relatedIdentifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    citeAsReference: fhir_types.Reference | None = None
    citeAsMarkdown: StrictStr | None = None
    type: fhir_types.CodeableConcept | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    subject: EvidenceReportSubject
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    relatesTo: Annotated[list[EvidenceReportRelatesTo], Field(min_length=1)] | None = None
    section: Annotated[list[EvidenceReportSection], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'EvidenceReport':
        _present = sum(1 for _f in ('citeAsReference', 'citeAsMarkdown',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('citeAs[x] allows at most one value')
        return self

class EvidenceVariableCharacteristicDefinitionByTypeAndValue(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    method: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    device: fhir_types.Reference | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueBoolean: StrictBool | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    valueReference: fhir_types.Reference | None = None
    valueId: FHIRId | None = None
    offset: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'EvidenceVariableCharacteristicDefinitionByTypeAndValue':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueBoolean', 'valueQuantity', 'valueRange', 'valueReference', 'valueId',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class EvidenceVariableCharacteristicDefinitionByCombination(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: Literal['all-of', 'any-of', 'at-least', 'at-most', 'dataset', 'net-effect', 'statistical']
    threshold: FHIRPositiveInt | None = None
    characteristic: Annotated[list[EvidenceVariableCharacteristic], Field(min_length=1)]
class EvidenceVariableCharacteristicTimeFromEvent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    eventCodeableConcept: fhir_types.CodeableConcept | None = None
    eventReference: fhir_types.Reference | None = None
    eventDateTime: FHIRDateTime | None = None
    eventId: FHIRId | None = None
    quantity: fhir_types.Quantity | None = None
    range: fhir_types.Range | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'EvidenceVariableCharacteristicTimeFromEvent':
        _present = sum(1 for _f in ('eventCodeableConcept', 'eventReference', 'eventDateTime', 'eventId',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('event[x] allows at most one value')
        return self
class EvidenceVariableCharacteristic(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRId | None = None
    description: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    exclude: StrictBool | None = None
    definitionReference: fhir_types.Reference | None = None
    definitionCanonical: StrictStr | None = None
    definitionCodeableConcept: fhir_types.CodeableConcept | None = None
    definitionExpression: fhir_types.Expression | None = None
    definitionId: FHIRId | None = None
    definitionByTypeAndValue: EvidenceVariableCharacteristicDefinitionByTypeAndValue | None = None
    definitionByCombination: EvidenceVariableCharacteristicDefinitionByCombination | None = None
    instancesQuantity: fhir_types.Quantity | None = None
    instancesRange: fhir_types.Range | None = None
    durationQuantity: fhir_types.Quantity | None = None
    durationRange: fhir_types.Range | None = None
    timeFromEvent: Annotated[list[EvidenceVariableCharacteristicTimeFromEvent], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'EvidenceVariableCharacteristic':
        _present = sum(1 for _f in ('instancesQuantity', 'instancesRange',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('instances[x] allows at most one value')
        _present = sum(1 for _f in ('durationQuantity', 'durationRange',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('duration[x] allows at most one value')
        return self
class EvidenceVariableCategory(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'EvidenceVariableCategory':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueQuantity', 'valueRange',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class EvidenceVariable(DomainResourceModel):
    resourceType: Literal['EvidenceVariable']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    shortTitle: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    actual: StrictBool | None = None
    characteristic: Annotated[list[EvidenceVariableCharacteristic], Field(min_length=1)] | None = None
    handling: Literal['continuous', 'dichotomous', 'ordinal', 'polychotomous'] | None = None
    category: Annotated[list[EvidenceVariableCategory], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'EvidenceVariable':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class ExampleScenarioActor(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    key: FHIRString
    type: Literal['person', 'system']
    title: FHIRString
    description: StrictStr | None = None
class ExampleScenarioInstanceVersion(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    key: FHIRString
    title: FHIRString
    description: StrictStr | None = None
    content: fhir_types.Reference | None = None
class ExampleScenarioInstanceContainedInstance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    instanceReference: FHIRString
    versionReference: FHIRString | None = None
class ExampleScenarioInstance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    key: FHIRString
    structureType: fhir_types.Coding
    structureVersion: FHIRString | None = None
    structureProfileCanonical: StrictStr | None = None
    structureProfileUri: StrictStr | None = None
    title: FHIRString
    description: StrictStr | None = None
    content: fhir_types.Reference | None = None
    version: Annotated[list[ExampleScenarioInstanceVersion], Field(min_length=1)] | None = None
    containedInstance: Annotated[list[ExampleScenarioInstanceContainedInstance], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ExampleScenarioInstance':
        _present = sum(1 for _f in ('structureProfileCanonical', 'structureProfileUri',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('structureProfile[x] allows at most one value')
        return self
class ExampleScenarioProcessStepOperation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.Coding | None = None
    title: FHIRString
    initiator: FHIRString | None = None
    receiver: FHIRString | None = None
    description: StrictStr | None = None
    initiatorActive: StrictBool | None = None
    receiverActive: StrictBool | None = None
    request: ExampleScenarioInstanceContainedInstance | None = None
    response: ExampleScenarioInstanceContainedInstance | None = None
class ExampleScenarioProcessStepAlternative(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    title: FHIRString
    description: StrictStr | None = None
    step: Annotated[list[ExampleScenarioProcessStep], Field(min_length=1)] | None = None
class ExampleScenarioProcessStep(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    number: FHIRString | None = None
    process: ExampleScenarioProcess | None = None
    workflow: StrictStr | None = None
    operation: ExampleScenarioProcessStepOperation | None = None
    alternative: Annotated[list[ExampleScenarioProcessStepAlternative], Field(min_length=1)] | None = None
    pause: StrictBool | None = None
class ExampleScenarioProcess(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    title: FHIRString
    description: StrictStr | None = None
    preConditions: StrictStr | None = None
    postConditions: StrictStr | None = None
    step: Annotated[list[ExampleScenarioProcessStep], Field(min_length=1)] | None = None
class ExampleScenario(DomainResourceModel):
    resourceType: Literal['ExampleScenario']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    actor: Annotated[list[ExampleScenarioActor], Field(min_length=1)] | None = None
    instance: Annotated[list[ExampleScenarioInstance], Field(min_length=1)] | None = None
    process: Annotated[list[ExampleScenarioProcess], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ExampleScenario':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class ExplanationOfBenefitRelated(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    claim: fhir_types.Reference | None = None
    relationship: fhir_types.CodeableConcept | None = None
    reference: fhir_types.Identifier | None = None
class ExplanationOfBenefitEvent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    whenDateTime: FHIRDateTime | None = None
    whenPeriod: fhir_types.Period | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ExplanationOfBenefitEvent':
        _present = sum(1 for _f in ('whenDateTime', 'whenPeriod',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('when[x] requires exactly one value')
        return self
class ExplanationOfBenefitPayee(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    party: fhir_types.Reference | None = None
class ExplanationOfBenefitCareTeam(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    provider: fhir_types.Reference
    responsible: StrictBool | None = None
    role: fhir_types.CodeableConcept | None = None
    specialty: fhir_types.CodeableConcept | None = None
class ExplanationOfBenefitSupportingInfo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    category: fhir_types.CodeableConcept
    code: fhir_types.CodeableConcept | None = None
    timingDate: FHIRDate | None = None
    timingPeriod: fhir_types.Period | None = None
    valueBoolean: StrictBool | None = None
    valueString: FHIRString | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueReference: fhir_types.Reference | None = None
    valueIdentifier: fhir_types.Identifier | None = None
    reason: fhir_types.Coding | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ExplanationOfBenefitSupportingInfo':
        _present = sum(1 for _f in ('timingDate', 'timingPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('timing[x] allows at most one value')
        _present = sum(1 for _f in ('valueBoolean', 'valueString', 'valueQuantity', 'valueAttachment', 'valueReference', 'valueIdentifier',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class ExplanationOfBenefitDiagnosis(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    diagnosisCodeableConcept: fhir_types.CodeableConcept | None = None
    diagnosisReference: fhir_types.Reference | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    onAdmission: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ExplanationOfBenefitDiagnosis':
        _present = sum(1 for _f in ('diagnosisCodeableConcept', 'diagnosisReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('diagnosis[x] requires exactly one value')
        return self
class ExplanationOfBenefitProcedure(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    date: FHIRDateTime | None = None
    procedureCodeableConcept: fhir_types.CodeableConcept | None = None
    procedureReference: fhir_types.Reference | None = None
    udi: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ExplanationOfBenefitProcedure':
        _present = sum(1 for _f in ('procedureCodeableConcept', 'procedureReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('procedure[x] requires exactly one value')
        return self
class ExplanationOfBenefitInsurance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    focal: StrictBool
    coverage: fhir_types.Reference
    preAuthRef: Annotated[list[FHIRString], Field(min_length=1)] | None = None
class ExplanationOfBenefitAccident(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    date: FHIRDate | None = None
    type: fhir_types.CodeableConcept | None = None
    locationAddress: fhir_types.Address | None = None
    locationReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ExplanationOfBenefitAccident':
        _present = sum(1 for _f in ('locationAddress', 'locationReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('location[x] allows at most one value')
        return self
class ExplanationOfBenefitItemBodySite(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    site: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)]
    subSite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class ExplanationOfBenefitItemReviewOutcome(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    decision: fhir_types.CodeableConcept | None = None
    reason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    preAuthRef: FHIRString | None = None
    preAuthPeriod: fhir_types.Period | None = None
class ExplanationOfBenefitItemAdjudication(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept
    reason: fhir_types.CodeableConcept | None = None
    amount: fhir_types.Money | None = None
    quantity: fhir_types.Quantity | None = None
class ExplanationOfBenefitItemDetailSubDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    revenue: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept | None = None
    productOrServiceEnd: fhir_types.CodeableConcept | None = None
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    programCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    patientPaid: fhir_types.Money | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    tax: fhir_types.Money | None = None
    net: fhir_types.Money | None = None
    udi: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    reviewOutcome: ExplanationOfBenefitItemReviewOutcome | None = None
    adjudication: Annotated[list[ExplanationOfBenefitItemAdjudication], Field(min_length=1)] | None = None
class ExplanationOfBenefitItemDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    revenue: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept | None = None
    productOrServiceEnd: fhir_types.CodeableConcept | None = None
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    programCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    patientPaid: fhir_types.Money | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    tax: fhir_types.Money | None = None
    net: fhir_types.Money | None = None
    udi: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    reviewOutcome: ExplanationOfBenefitItemReviewOutcome | None = None
    adjudication: Annotated[list[ExplanationOfBenefitItemAdjudication], Field(min_length=1)] | None = None
    subDetail: Annotated[list[ExplanationOfBenefitItemDetailSubDetail], Field(min_length=1)] | None = None
class ExplanationOfBenefitItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    careTeamSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    diagnosisSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    procedureSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    informationSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    revenue: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept | None = None
    productOrServiceEnd: fhir_types.CodeableConcept | None = None
    request: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    programCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    servicedDate: FHIRDate | None = None
    servicedPeriod: fhir_types.Period | None = None
    locationCodeableConcept: fhir_types.CodeableConcept | None = None
    locationAddress: fhir_types.Address | None = None
    locationReference: fhir_types.Reference | None = None
    patientPaid: fhir_types.Money | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    tax: fhir_types.Money | None = None
    net: fhir_types.Money | None = None
    udi: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    bodySite: Annotated[list[ExplanationOfBenefitItemBodySite], Field(min_length=1)] | None = None
    encounter: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    reviewOutcome: ExplanationOfBenefitItemReviewOutcome | None = None
    adjudication: Annotated[list[ExplanationOfBenefitItemAdjudication], Field(min_length=1)] | None = None
    detail: Annotated[list[ExplanationOfBenefitItemDetail], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ExplanationOfBenefitItem':
        _present = sum(1 for _f in ('servicedDate', 'servicedPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('serviced[x] allows at most one value')
        _present = sum(1 for _f in ('locationCodeableConcept', 'locationAddress', 'locationReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('location[x] allows at most one value')
        return self
class ExplanationOfBenefitAddItemBodySite(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    site: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)]
    subSite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class ExplanationOfBenefitAddItemDetailSubDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    revenue: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept | None = None
    productOrServiceEnd: fhir_types.CodeableConcept | None = None
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    patientPaid: fhir_types.Money | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    tax: fhir_types.Money | None = None
    net: fhir_types.Money | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    reviewOutcome: ExplanationOfBenefitItemReviewOutcome | None = None
    adjudication: Annotated[list[ExplanationOfBenefitItemAdjudication], Field(min_length=1)] | None = None
class ExplanationOfBenefitAddItemDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    revenue: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept | None = None
    productOrServiceEnd: fhir_types.CodeableConcept | None = None
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    patientPaid: fhir_types.Money | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    tax: fhir_types.Money | None = None
    net: fhir_types.Money | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    reviewOutcome: ExplanationOfBenefitItemReviewOutcome | None = None
    adjudication: Annotated[list[ExplanationOfBenefitItemAdjudication], Field(min_length=1)] | None = None
    subDetail: Annotated[list[ExplanationOfBenefitAddItemDetailSubDetail], Field(min_length=1)] | None = None
class ExplanationOfBenefitAddItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    detailSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    subDetailSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    provider: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    revenue: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept | None = None
    productOrServiceEnd: fhir_types.CodeableConcept | None = None
    request: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    programCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    servicedDate: FHIRDate | None = None
    servicedPeriod: fhir_types.Period | None = None
    locationCodeableConcept: fhir_types.CodeableConcept | None = None
    locationAddress: fhir_types.Address | None = None
    locationReference: fhir_types.Reference | None = None
    patientPaid: fhir_types.Money | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    tax: fhir_types.Money | None = None
    net: fhir_types.Money | None = None
    bodySite: Annotated[list[ExplanationOfBenefitAddItemBodySite], Field(min_length=1)] | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    reviewOutcome: ExplanationOfBenefitItemReviewOutcome | None = None
    adjudication: Annotated[list[ExplanationOfBenefitItemAdjudication], Field(min_length=1)] | None = None
    detail: Annotated[list[ExplanationOfBenefitAddItemDetail], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ExplanationOfBenefitAddItem':
        _present = sum(1 for _f in ('servicedDate', 'servicedPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('serviced[x] allows at most one value')
        _present = sum(1 for _f in ('locationCodeableConcept', 'locationAddress', 'locationReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('location[x] allows at most one value')
        return self
class ExplanationOfBenefitTotal(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept
    amount: fhir_types.Money
class ExplanationOfBenefitPayment(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    adjustment: fhir_types.Money | None = None
    adjustmentReason: fhir_types.CodeableConcept | None = None
    date: FHIRDate | None = None
    amount: fhir_types.Money | None = None
    identifier: fhir_types.Identifier | None = None
class ExplanationOfBenefitProcessNote(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    number: FHIRPositiveInt | None = None
    type: fhir_types.CodeableConcept | None = None
    text: FHIRString | None = None
    language: fhir_types.CodeableConcept | None = None
class ExplanationOfBenefitBenefitBalanceFinancial(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    allowedUnsignedInt: FHIRUnsignedInt | None = None
    allowedString: FHIRString | None = None
    allowedMoney: fhir_types.Money | None = None
    usedUnsignedInt: FHIRUnsignedInt | None = None
    usedMoney: fhir_types.Money | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ExplanationOfBenefitBenefitBalanceFinancial':
        _present = sum(1 for _f in ('allowedUnsignedInt', 'allowedString', 'allowedMoney',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('allowed[x] allows at most one value')
        _present = sum(1 for _f in ('usedUnsignedInt', 'usedMoney',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('used[x] allows at most one value')
        return self
class ExplanationOfBenefitBenefitBalance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept
    excluded: StrictBool | None = None
    name: FHIRString | None = None
    description: FHIRString | None = None
    network: fhir_types.CodeableConcept | None = None
    unit: fhir_types.CodeableConcept | None = None
    term: fhir_types.CodeableConcept | None = None
    financial: Annotated[list[ExplanationOfBenefitBenefitBalanceFinancial], Field(min_length=1)] | None = None
class ExplanationOfBenefit(DomainResourceModel):
    resourceType: Literal['ExplanationOfBenefit']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    traceNumber: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    type: fhir_types.CodeableConcept
    subType: fhir_types.CodeableConcept | None = None
    use: Literal['claim', 'preauthorization', 'predetermination']
    patient: fhir_types.Reference
    billablePeriod: fhir_types.Period | None = None
    created: FHIRDateTime
    enterer: fhir_types.Reference | None = None
    insurer: fhir_types.Reference | None = None
    provider: fhir_types.Reference | None = None
    priority: fhir_types.CodeableConcept | None = None
    fundsReserveRequested: fhir_types.CodeableConcept | None = None
    fundsReserve: fhir_types.CodeableConcept | None = None
    related: Annotated[list[ExplanationOfBenefitRelated], Field(min_length=1)] | None = None
    prescription: fhir_types.Reference | None = None
    originalPrescription: fhir_types.Reference | None = None
    event: Annotated[list[ExplanationOfBenefitEvent], Field(min_length=1)] | None = None
    payee: ExplanationOfBenefitPayee | None = None
    referral: fhir_types.Reference | None = None
    encounter: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    facility: fhir_types.Reference | None = None
    claim: fhir_types.Reference | None = None
    claimResponse: fhir_types.Reference | None = None
    outcome: Literal['complete', 'error', 'partial', 'queued']
    decision: fhir_types.CodeableConcept | None = None
    disposition: FHIRString | None = None
    preAuthRef: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    preAuthRefPeriod: Annotated[list[fhir_types.Period], Field(min_length=1)] | None = None
    diagnosisRelatedGroup: fhir_types.CodeableConcept | None = None
    careTeam: Annotated[list[ExplanationOfBenefitCareTeam], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[ExplanationOfBenefitSupportingInfo], Field(min_length=1)] | None = None
    diagnosis: Annotated[list[ExplanationOfBenefitDiagnosis], Field(min_length=1)] | None = None
    procedure: Annotated[list[ExplanationOfBenefitProcedure], Field(min_length=1)] | None = None
    precedence: FHIRPositiveInt | None = None
    insurance: Annotated[list[ExplanationOfBenefitInsurance], Field(min_length=1)] | None = None
    accident: ExplanationOfBenefitAccident | None = None
    patientPaid: fhir_types.Money | None = None
    item: Annotated[list[ExplanationOfBenefitItem], Field(min_length=1)] | None = None
    addItem: Annotated[list[ExplanationOfBenefitAddItem], Field(min_length=1)] | None = None
    adjudication: Annotated[list[ExplanationOfBenefitItemAdjudication], Field(min_length=1)] | None = None
    total: Annotated[list[ExplanationOfBenefitTotal], Field(min_length=1)] | None = None
    payment: ExplanationOfBenefitPayment | None = None
    formCode: fhir_types.CodeableConcept | None = None
    form: fhir_types.Attachment | None = None
    processNote: Annotated[list[ExplanationOfBenefitProcessNote], Field(min_length=1)] | None = None
    benefitPeriod: fhir_types.Period | None = None
    benefitBalance: Annotated[list[ExplanationOfBenefitBenefitBalance], Field(min_length=1)] | None = None

class FamilyMemberHistoryParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class FamilyMemberHistoryCondition(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    outcome: fhir_types.CodeableConcept | None = None
    contributedToDeath: StrictBool | None = None
    onsetAge: fhir_types.Age | None = None
    onsetRange: fhir_types.Range | None = None
    onsetPeriod: fhir_types.Period | None = None
    onsetString: FHIRString | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'FamilyMemberHistoryCondition':
        _present = sum(1 for _f in ('onsetAge', 'onsetRange', 'onsetPeriod', 'onsetString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('onset[x] allows at most one value')
        return self
class FamilyMemberHistoryProcedure(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    outcome: fhir_types.CodeableConcept | None = None
    contributedToDeath: StrictBool | None = None
    performedAge: fhir_types.Age | None = None
    performedRange: fhir_types.Range | None = None
    performedPeriod: fhir_types.Period | None = None
    performedString: FHIRString | None = None
    performedDateTime: FHIRDateTime | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'FamilyMemberHistoryProcedure':
        _present = sum(1 for _f in ('performedAge', 'performedRange', 'performedPeriod', 'performedString', 'performedDateTime',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('performed[x] allows at most one value')
        return self
class FamilyMemberHistory(DomainResourceModel):
    resourceType: Literal['FamilyMemberHistory']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiatesUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    status: Literal['completed', 'entered-in-error', 'health-unknown', 'partial']
    dataAbsentReason: fhir_types.CodeableConcept | None = None
    patient: fhir_types.Reference
    date: FHIRDateTime | None = None
    participant: Annotated[list[FamilyMemberHistoryParticipant], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    relationship: fhir_types.CodeableConcept
    sex: fhir_types.CodeableConcept | None = None
    bornPeriod: fhir_types.Period | None = None
    bornDate: FHIRDate | None = None
    bornString: FHIRString | None = None
    ageAge: fhir_types.Age | None = None
    ageRange: fhir_types.Range | None = None
    ageString: FHIRString | None = None
    estimatedAge: StrictBool | None = None
    deceasedBoolean: StrictBool | None = None
    deceasedAge: fhir_types.Age | None = None
    deceasedRange: fhir_types.Range | None = None
    deceasedDate: FHIRDate | None = None
    deceasedString: FHIRString | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    condition: Annotated[list[FamilyMemberHistoryCondition], Field(min_length=1)] | None = None
    procedure: Annotated[list[FamilyMemberHistoryProcedure], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'FamilyMemberHistory':
        _present = sum(1 for _f in ('bornPeriod', 'bornDate', 'bornString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('born[x] allows at most one value')
        _present = sum(1 for _f in ('ageAge', 'ageRange', 'ageString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('age[x] allows at most one value')
        _present = sum(1 for _f in ('deceasedBoolean', 'deceasedAge', 'deceasedRange', 'deceasedDate', 'deceasedString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('deceased[x] allows at most one value')
        return self

class Flag(DomainResourceModel):
    resourceType: Literal['Flag']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'entered-in-error', 'inactive']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    subject: fhir_types.Reference
    period: fhir_types.Period | None = None
    encounter: fhir_types.Reference | None = None
    author: fhir_types.Reference | None = None

class FormularyItem(DomainResourceModel):
    resourceType: Literal['FormularyItem']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    status: Literal['active', 'entered-in-error', 'inactive'] | None = None

class GenomicStudyAnalysisInput(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    file: fhir_types.Reference | None = None
    type: fhir_types.CodeableConcept | None = None
    generatedByIdentifier: fhir_types.Identifier | None = None
    generatedByReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'GenomicStudyAnalysisInput':
        _present = sum(1 for _f in ('generatedByIdentifier', 'generatedByReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('generatedBy[x] allows at most one value')
        return self
class GenomicStudyAnalysisOutput(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    file: fhir_types.Reference | None = None
    type: fhir_types.CodeableConcept | None = None
class GenomicStudyAnalysisPerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    actor: fhir_types.Reference | None = None
    role: fhir_types.CodeableConcept | None = None
class GenomicStudyAnalysisDevice(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    device: fhir_types.Reference | None = None
    function: fhir_types.CodeableConcept | None = None
class GenomicStudyAnalysis(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    methodType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    changeType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    genomeBuild: fhir_types.CodeableConcept | None = None
    instantiatesCanonical: StrictStr | None = None
    instantiatesUri: StrictStr | None = None
    title: FHIRString | None = None
    focus: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    specimen: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    date: FHIRDateTime | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    protocolPerformed: fhir_types.Reference | None = None
    regionsStudied: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    regionsCalled: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    input: Annotated[list[GenomicStudyAnalysisInput], Field(min_length=1)] | None = None
    output: Annotated[list[GenomicStudyAnalysisOutput], Field(min_length=1)] | None = None
    performer: Annotated[list[GenomicStudyAnalysisPerformer], Field(min_length=1)] | None = None
    device: Annotated[list[GenomicStudyAnalysisDevice], Field(min_length=1)] | None = None
class GenomicStudy(DomainResourceModel):
    resourceType: Literal['GenomicStudy']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['available', 'cancelled', 'entered-in-error', 'registered', 'unknown']
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    startDate: FHIRDateTime | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    referrer: fhir_types.Reference | None = None
    interpreter: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    instantiatesCanonical: StrictStr | None = None
    instantiatesUri: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    analysis: Annotated[list[GenomicStudyAnalysis], Field(min_length=1)] | None = None

class GoalTarget(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    measure: fhir_types.CodeableConcept | None = None
    detailQuantity: fhir_types.Quantity | None = None
    detailRange: fhir_types.Range | None = None
    detailCodeableConcept: fhir_types.CodeableConcept | None = None
    detailString: FHIRString | None = None
    detailBoolean: StrictBool | None = None
    detailInteger: FHIRInteger | None = None
    detailRatio: fhir_types.Ratio | None = None
    dueDate: FHIRDate | None = None
    dueDuration: fhir_types.Duration | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'GoalTarget':
        _present = sum(1 for _f in ('detailQuantity', 'detailRange', 'detailCodeableConcept', 'detailString', 'detailBoolean', 'detailInteger', 'detailRatio',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('detail[x] allows at most one value')
        _present = sum(1 for _f in ('dueDate', 'dueDuration',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('due[x] allows at most one value')
        return self
class Goal(DomainResourceModel):
    resourceType: Literal['Goal']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    lifecycleStatus: Literal['accepted', 'active', 'cancelled', 'completed', 'entered-in-error', 'on-hold', 'planned', 'proposed', 'rejected']
    achievementStatus: fhir_types.CodeableConcept | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    continuous: StrictBool | None = None
    priority: fhir_types.CodeableConcept | None = None
    description: fhir_types.CodeableConcept
    subject: fhir_types.Reference
    startDate: FHIRDate | None = None
    startCodeableConcept: fhir_types.CodeableConcept | None = None
    target: Annotated[list[GoalTarget], Field(min_length=1)] | None = None
    statusDate: FHIRDate | None = None
    statusReason: FHIRString | None = None
    source: fhir_types.Reference | None = None
    addresses: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    outcome: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Goal':
        _present = sum(1 for _f in ('startDate', 'startCodeableConcept',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('start[x] allows at most one value')
        return self

class GraphDefinitionNode(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    nodeId: FHIRId
    description: FHIRString | None = None
    type: FHIRCode
    profile: StrictStr | None = None
class GraphDefinitionLinkCompartment(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    use: Literal['requires', 'where']
    rule: Literal['custom', 'different', 'identical', 'matching']
    code: Literal['Device', 'Encounter', 'EpisodeOfCare', 'Patient', 'Practitioner', 'RelatedPerson']
    expression: FHIRString | None = None
    description: FHIRString | None = None
class GraphDefinitionLink(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    min: FHIRInteger | None = None
    max: FHIRString | None = None
    sourceId: FHIRId
    path: FHIRString | None = None
    sliceName: FHIRString | None = None
    targetId: FHIRId
    params: FHIRString | None = None
    compartment: Annotated[list[GraphDefinitionLinkCompartment], Field(min_length=1)] | None = None
class GraphDefinition(DomainResourceModel):
    resourceType: Literal['GraphDefinition']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    start: FHIRId | None = None
    node: Annotated[list[GraphDefinitionNode], Field(min_length=1)] | None = None
    link: Annotated[list[GraphDefinitionLink], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'GraphDefinition':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class GroupCharacteristic(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueBoolean: StrictBool | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    valueReference: fhir_types.Reference | None = None
    exclude: StrictBool
    period: fhir_types.Period | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'GroupCharacteristic':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueBoolean', 'valueQuantity', 'valueRange', 'valueReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class GroupMember(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    entity: fhir_types.Reference
    period: fhir_types.Period | None = None
    inactive: StrictBool | None = None
class Group(DomainResourceModel):
    resourceType: Literal['Group']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    type: Literal['animal', 'careteam', 'device', 'healthcareservice', 'location', 'organization', 'person', 'practitioner', 'relatedperson', 'specimen']
    membership: Literal['definitional', 'enumerated']
    code: fhir_types.CodeableConcept | None = None
    name: FHIRString | None = None
    description: StrictStr | None = None
    quantity: FHIRUnsignedInt | None = None
    managingEntity: fhir_types.Reference | None = None
    characteristic: Annotated[list[GroupCharacteristic], Field(min_length=1)] | None = None
    member: Annotated[list[GroupMember], Field(min_length=1)] | None = None

class GuidanceResponse(DomainResourceModel):
    resourceType: Literal['GuidanceResponse']
    requestIdentifier: fhir_types.Identifier | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    moduleUri: StrictStr | None = None
    moduleCanonical: StrictStr | None = None
    moduleCodeableConcept: fhir_types.CodeableConcept | None = None
    status: Literal['data-requested', 'data-required', 'entered-in-error', 'failure', 'in-progress', 'success']
    subject: fhir_types.Reference | None = None
    encounter: fhir_types.Reference | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    performer: fhir_types.Reference | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    evaluationMessage: fhir_types.Reference | None = None
    outputParameters: fhir_types.Reference | None = None
    result: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    dataRequirement: Annotated[list[fhir_types.DataRequirement], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'GuidanceResponse':
        _present = sum(1 for _f in ('moduleUri', 'moduleCanonical', 'moduleCodeableConcept',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('module[x] requires exactly one value')
        return self

class HealthcareServiceEligibility(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    comment: StrictStr | None = None
class HealthcareService(DomainResourceModel):
    resourceType: Literal['HealthcareService']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    providedBy: fhir_types.Reference | None = None
    offeredIn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    specialty: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    location: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    comment: StrictStr | None = None
    extraDetails: StrictStr | None = None
    photo: fhir_types.Attachment | None = None
    contact: Annotated[list[fhir_types.ExtendedContactDetail], Field(min_length=1)] | None = None
    coverageArea: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    serviceProvisionCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    eligibility: Annotated[list[HealthcareServiceEligibility], Field(min_length=1)] | None = None
    program: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    characteristic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    communication: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    referralMethod: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    appointmentRequired: StrictBool | None = None
    availability: Annotated[list[fhir_types.Availability], Field(min_length=1)] | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class ImagingSelectionPerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference | None = None
class ImagingSelectionInstanceImageRegion2D(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    regionType: Literal['circle', 'ellipse', 'interpolated', 'point', 'polyline']
    coordinate: Annotated[list[FHIRDecimal], Field(min_length=1)]
class ImagingSelectionInstanceImageRegion3D(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    regionType: Literal['ellipse', 'ellipsoid', 'multipoint', 'point', 'polygon', 'polyline']
    coordinate: Annotated[list[FHIRDecimal], Field(min_length=1)]
class ImagingSelectionInstance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    uid: FHIRId
    number: FHIRUnsignedInt | None = None
    sopClass: fhir_types.Coding | None = None
    subset: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    imageRegion2D: Annotated[list[ImagingSelectionInstanceImageRegion2D], Field(min_length=1)] | None = None
    imageRegion3D: Annotated[list[ImagingSelectionInstanceImageRegion3D], Field(min_length=1)] | None = None
class ImagingSelection(DomainResourceModel):
    resourceType: Literal['ImagingSelection']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['available', 'entered-in-error', 'unknown']
    subject: fhir_types.Reference | None = None
    issued: FHIRInstant | None = None
    performer: Annotated[list[ImagingSelectionPerformer], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    studyUid: FHIRId | None = None
    derivedFrom: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    seriesUid: FHIRId | None = None
    seriesNumber: FHIRUnsignedInt | None = None
    frameOfReferenceUid: FHIRId | None = None
    bodySite: fhir_types.CodeableReference | None = None
    focus: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    instance: Annotated[list[ImagingSelectionInstance], Field(min_length=1)] | None = None

class ImagingStudySeriesPerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class ImagingStudySeriesInstance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    uid: FHIRId
    sopClass: fhir_types.Coding
    number: FHIRUnsignedInt | None = None
    title: FHIRString | None = None
class ImagingStudySeries(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    uid: FHIRId
    number: FHIRUnsignedInt | None = None
    modality: fhir_types.CodeableConcept
    description: FHIRString | None = None
    numberOfInstances: FHIRUnsignedInt | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    bodySite: fhir_types.CodeableReference | None = None
    laterality: fhir_types.CodeableConcept | None = None
    specimen: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    started: FHIRDateTime | None = None
    performer: Annotated[list[ImagingStudySeriesPerformer], Field(min_length=1)] | None = None
    instance: Annotated[list[ImagingStudySeriesInstance], Field(min_length=1)] | None = None
class ImagingStudy(DomainResourceModel):
    resourceType: Literal['ImagingStudy']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['available', 'cancelled', 'entered-in-error', 'registered', 'unknown']
    modality: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    started: FHIRDateTime | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    referrer: fhir_types.Reference | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    numberOfSeries: FHIRUnsignedInt | None = None
    numberOfInstances: FHIRUnsignedInt | None = None
    procedure: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    series: Annotated[list[ImagingStudySeries], Field(min_length=1)] | None = None

class ImmunizationPerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class ImmunizationProgramEligibility(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    program: fhir_types.CodeableConcept
    programStatus: fhir_types.CodeableConcept
class ImmunizationReaction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    date: FHIRDateTime | None = None
    manifestation: fhir_types.CodeableReference | None = None
    reported: StrictBool | None = None
class ImmunizationProtocolApplied(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    series: FHIRString | None = None
    authority: fhir_types.Reference | None = None
    targetDisease: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    doseNumber: FHIRString
    seriesDoses: FHIRString | None = None
class Immunization(DomainResourceModel):
    resourceType: Literal['Immunization']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['completed', 'entered-in-error', 'not-done']
    statusReason: fhir_types.CodeableConcept | None = None
    vaccineCode: fhir_types.CodeableConcept
    administeredProduct: fhir_types.CodeableReference | None = None
    manufacturer: fhir_types.CodeableReference | None = None
    lotNumber: FHIRString | None = None
    expirationDate: FHIRDate | None = None
    patient: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    supportingInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrenceString: FHIRString | None = None
    primarySource: StrictBool | None = None
    informationSource: fhir_types.CodeableReference | None = None
    location: fhir_types.Reference | None = None
    site: fhir_types.CodeableConcept | None = None
    route: fhir_types.CodeableConcept | None = None
    doseQuantity: fhir_types.SimpleQuantity | None = None
    performer: Annotated[list[ImmunizationPerformer], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    isSubpotent: StrictBool | None = None
    subpotentReason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    programEligibility: Annotated[list[ImmunizationProgramEligibility], Field(min_length=1)] | None = None
    fundingSource: fhir_types.CodeableConcept | None = None
    reaction: Annotated[list[ImmunizationReaction], Field(min_length=1)] | None = None
    protocolApplied: Annotated[list[ImmunizationProtocolApplied], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Immunization':
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrenceString',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('occurrence[x] requires exactly one value')
        return self

class ImmunizationEvaluation(DomainResourceModel):
    resourceType: Literal['ImmunizationEvaluation']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['completed', 'entered-in-error']
    patient: fhir_types.Reference
    date: FHIRDateTime | None = None
    authority: fhir_types.Reference | None = None
    targetDisease: fhir_types.CodeableConcept
    immunizationEvent: fhir_types.Reference
    doseStatus: fhir_types.CodeableConcept
    doseStatusReason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    series: FHIRString | None = None
    doseNumber: FHIRString | None = None
    seriesDoses: FHIRString | None = None

class ImmunizationRecommendationRecommendationDateCriterion(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    value: FHIRDateTime
class ImmunizationRecommendationRecommendation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    vaccineCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    targetDisease: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    contraindicatedVaccineCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    forecastStatus: fhir_types.CodeableConcept
    forecastReason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    dateCriterion: Annotated[list[ImmunizationRecommendationRecommendationDateCriterion], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    series: FHIRString | None = None
    doseNumber: FHIRString | None = None
    seriesDoses: FHIRString | None = None
    supportingImmunization: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    supportingPatientInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class ImmunizationRecommendation(DomainResourceModel):
    resourceType: Literal['ImmunizationRecommendation']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    patient: fhir_types.Reference
    date: FHIRDateTime
    authority: fhir_types.Reference | None = None
    recommendation: Annotated[list[ImmunizationRecommendationRecommendation], Field(min_length=1)]

class ImplementationGuideDependsOn(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    uri: StrictStr
    packageId: FHIRId | None = None
    version: FHIRString | None = None
    reason: StrictStr | None = None
class ImplementationGuideGlobal(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: FHIRCode
    profile: StrictStr
class ImplementationGuideDefinitionGrouping(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    description: StrictStr | None = None
class ImplementationGuideDefinitionResource(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    reference: fhir_types.Reference
    fhirVersion: Annotated[list[Literal['0.0', '0.0.80', '0.0.81', '0.0.82', '0.01', '0.05', '0.06', '0.11', '0.4', '0.4.0', '0.5', '0.5.0', '1.0', '1.0.0', '1.0.1', '1.0.2', '1.1', '1.1.0', '1.4', '1.4.0', '1.6', '1.6.0', '1.8', '1.8.0', '3.0', '3.0.0', '3.0.1', '3.0.2', '3.3', '3.3.0', '3.5', '3.5.0', '4.0', '4.0.0', '4.0.1', '4.1', '4.1.0', '4.2', '4.2.0', '4.3', '4.3.0', '4.3.0-cibuild', '4.3.0-snapshot1', '4.4', '4.4.0', '4.5', '4.5.0', '4.6', '4.6.0', '5.0', '5.0.0', '5.0.0-ballot', '5.0.0-cibuild', '5.0.0-draft-final', '5.0.0-snapshot1', '5.0.0-snapshot2', '5.0.0-snapshot3']], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    description: StrictStr | None = None
    isExample: StrictBool | None = None
    profile: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    groupingId: FHIRId | None = None
class ImplementationGuideDefinitionPage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sourceUrl: StrictStr | None = None
    sourceString: FHIRString | None = None
    sourceMarkdown: StrictStr | None = None
    name: StrictStr
    title: FHIRString
    generation: Literal['generated', 'html', 'markdown', 'xml']
    page: Annotated[list[ImplementationGuideDefinitionPage], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ImplementationGuideDefinitionPage':
        _present = sum(1 for _f in ('sourceUrl', 'sourceString', 'sourceMarkdown',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('source[x] allows at most one value')
        return self
class ImplementationGuideDefinitionParameter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.Coding
    value: FHIRString
class ImplementationGuideDefinitionTemplate(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    source: FHIRString
    scope: FHIRString | None = None
class ImplementationGuideDefinition(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    grouping: Annotated[list[ImplementationGuideDefinitionGrouping], Field(min_length=1)] | None = None
    resource: Annotated[list[ImplementationGuideDefinitionResource], Field(min_length=1)] | None = None
    page: ImplementationGuideDefinitionPage | None = None
    parameter: Annotated[list[ImplementationGuideDefinitionParameter], Field(min_length=1)] | None = None
    template: Annotated[list[ImplementationGuideDefinitionTemplate], Field(min_length=1)] | None = None
class ImplementationGuideManifestResource(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    reference: fhir_types.Reference
    isExample: StrictBool | None = None
    profile: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    relativePath: StrictStr | None = None
class ImplementationGuideManifestPage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    title: FHIRString | None = None
    anchor: Annotated[list[FHIRString], Field(min_length=1)] | None = None
class ImplementationGuideManifest(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    rendering: StrictStr | None = None
    resource: Annotated[list[ImplementationGuideManifestResource], Field(min_length=1)]
    page: Annotated[list[ImplementationGuideManifestPage], Field(min_length=1)] | None = None
    image: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    other: Annotated[list[FHIRString], Field(min_length=1)] | None = None
class ImplementationGuide(DomainResourceModel):
    resourceType: Literal['ImplementationGuide']
    url: StrictStr
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    packageId: FHIRId
    license: FHIRCode | None = None
    fhirVersion: Annotated[list[Literal['0.0', '0.0.80', '0.0.81', '0.0.82', '0.01', '0.05', '0.06', '0.11', '0.4', '0.4.0', '0.5', '0.5.0', '1.0', '1.0.0', '1.0.1', '1.0.2', '1.1', '1.1.0', '1.4', '1.4.0', '1.6', '1.6.0', '1.8', '1.8.0', '3.0', '3.0.0', '3.0.1', '3.0.2', '3.3', '3.3.0', '3.5', '3.5.0', '4.0', '4.0.0', '4.0.1', '4.1', '4.1.0', '4.2', '4.2.0', '4.3', '4.3.0', '4.3.0-cibuild', '4.3.0-snapshot1', '4.4', '4.4.0', '4.5', '4.5.0', '4.6', '4.6.0', '5.0', '5.0.0', '5.0.0-ballot', '5.0.0-cibuild', '5.0.0-draft-final', '5.0.0-snapshot1', '5.0.0-snapshot2', '5.0.0-snapshot3']], Field(min_length=1)]
    dependsOn: Annotated[list[ImplementationGuideDependsOn], Field(min_length=1)] | None = None
    global_: Annotated[list[ImplementationGuideGlobal], Field(min_length=1)] | None = Field(default=None, alias='global')
    definition: ImplementationGuideDefinition | None = None
    manifest: ImplementationGuideManifest | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ImplementationGuide':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class IngredientManufacturer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    role: Literal['actual', 'allowed', 'possible'] | None = None
    manufacturer: fhir_types.Reference
class IngredientSubstanceStrengthReferenceStrength(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    substance: fhir_types.CodeableReference
    strengthRatio: fhir_types.Ratio | None = None
    strengthRatioRange: fhir_types.RatioRange | None = None
    strengthQuantity: fhir_types.Quantity | None = None
    measurementPoint: FHIRString | None = None
    country: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'IngredientSubstanceStrengthReferenceStrength':
        _present = sum(1 for _f in ('strengthRatio', 'strengthRatioRange', 'strengthQuantity',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('strength[x] requires exactly one value')
        return self
class IngredientSubstanceStrength(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    presentationRatio: fhir_types.Ratio | None = None
    presentationRatioRange: fhir_types.RatioRange | None = None
    presentationCodeableConcept: fhir_types.CodeableConcept | None = None
    presentationQuantity: fhir_types.Quantity | None = None
    textPresentation: FHIRString | None = None
    concentrationRatio: fhir_types.Ratio | None = None
    concentrationRatioRange: fhir_types.RatioRange | None = None
    concentrationCodeableConcept: fhir_types.CodeableConcept | None = None
    concentrationQuantity: fhir_types.Quantity | None = None
    textConcentration: FHIRString | None = None
    basis: fhir_types.CodeableConcept | None = None
    measurementPoint: FHIRString | None = None
    country: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    referenceStrength: Annotated[list[IngredientSubstanceStrengthReferenceStrength], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'IngredientSubstanceStrength':
        _present = sum(1 for _f in ('presentationRatio', 'presentationRatioRange', 'presentationCodeableConcept', 'presentationQuantity',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('presentation[x] allows at most one value')
        _present = sum(1 for _f in ('concentrationRatio', 'concentrationRatioRange', 'concentrationCodeableConcept', 'concentrationQuantity',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('concentration[x] allows at most one value')
        return self
class IngredientSubstance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableReference
    strength: Annotated[list[IngredientSubstanceStrength], Field(min_length=1)] | None = None
class Ingredient(DomainResourceModel):
    resourceType: Literal['Ingredient']
    identifier: fhir_types.Identifier | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    for_: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = Field(default=None, alias='for')
    role: fhir_types.CodeableConcept
    function: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    group: fhir_types.CodeableConcept | None = None
    allergenicIndicator: StrictBool | None = None
    comment: StrictStr | None = None
    manufacturer: Annotated[list[IngredientManufacturer], Field(min_length=1)] | None = None
    substance: IngredientSubstance

class InsurancePlanCoverageBenefitLimit(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    value: fhir_types.Quantity | None = None
    code: fhir_types.CodeableConcept | None = None
class InsurancePlanCoverageBenefit(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    requirement: FHIRString | None = None
    limit: Annotated[list[InsurancePlanCoverageBenefitLimit], Field(min_length=1)] | None = None
class InsurancePlanCoverage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    network: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    benefit: Annotated[list[InsurancePlanCoverageBenefit], Field(min_length=1)]
class InsurancePlanPlanGeneralCost(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    groupSize: FHIRPositiveInt | None = None
    cost: fhir_types.Money | None = None
    comment: FHIRString | None = None
class InsurancePlanPlanSpecificCostBenefitCost(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    applicability: fhir_types.CodeableConcept | None = None
    qualifiers: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    value: fhir_types.Quantity | None = None
class InsurancePlanPlanSpecificCostBenefit(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    cost: Annotated[list[InsurancePlanPlanSpecificCostBenefitCost], Field(min_length=1)] | None = None
class InsurancePlanPlanSpecificCost(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept
    benefit: Annotated[list[InsurancePlanPlanSpecificCostBenefit], Field(min_length=1)] | None = None
class InsurancePlanPlan(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    coverageArea: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    network: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    generalCost: Annotated[list[InsurancePlanPlanGeneralCost], Field(min_length=1)] | None = None
    specificCost: Annotated[list[InsurancePlanPlanSpecificCost], Field(min_length=1)] | None = None
class InsurancePlan(DomainResourceModel):
    resourceType: Literal['InsurancePlan']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'draft', 'retired', 'unknown'] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    alias: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
    ownedBy: fhir_types.Reference | None = None
    administeredBy: fhir_types.Reference | None = None
    coverageArea: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    contact: Annotated[list[fhir_types.ExtendedContactDetail], Field(min_length=1)] | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    network: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    coverage: Annotated[list[InsurancePlanCoverage], Field(min_length=1)] | None = None
    plan: Annotated[list[InsurancePlanPlan], Field(min_length=1)] | None = None

class InventoryItemName(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    nameType: fhir_types.Coding
    language: FHIRCode
    name: FHIRString
class InventoryItemResponsibleOrganization(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    role: fhir_types.CodeableConcept
    organization: fhir_types.Reference
class InventoryItemDescription(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    language: FHIRCode | None = None
    description: FHIRString | None = None
class InventoryItemAssociation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    associationType: fhir_types.CodeableConcept
    relatedItem: fhir_types.Reference
    quantity: fhir_types.Ratio
class InventoryItemCharacteristic(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    characteristicType: fhir_types.CodeableConcept
    valueString: FHIRString | None = None
    valueInteger: FHIRInteger | None = None
    valueDecimal: FHIRDecimal | None = None
    valueBoolean: StrictBool | None = None
    valueUrl: StrictStr | None = None
    valueDateTime: FHIRDateTime | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    valueRatio: fhir_types.Ratio | None = None
    valueAnnotation: fhir_types.Annotation | None = None
    valueAddress: fhir_types.Address | None = None
    valueDuration: fhir_types.Duration | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'InventoryItemCharacteristic':
        _present = sum(1 for _f in ('valueString', 'valueInteger', 'valueDecimal', 'valueBoolean', 'valueUrl', 'valueDateTime', 'valueQuantity', 'valueRange', 'valueRatio', 'valueAnnotation', 'valueAddress', 'valueDuration', 'valueCodeableConcept',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class InventoryItemInstance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    lotNumber: FHIRString | None = None
    expiry: FHIRDateTime | None = None
    subject: fhir_types.Reference | None = None
    location: fhir_types.Reference | None = None
class InventoryItem(DomainResourceModel):
    resourceType: Literal['InventoryItem']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'entered-in-error', 'inactive', 'unknown']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    name: Annotated[list[InventoryItemName], Field(min_length=1)] | None = None
    responsibleOrganization: Annotated[list[InventoryItemResponsibleOrganization], Field(min_length=1)] | None = None
    description: InventoryItemDescription | None = None
    inventoryStatus: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    baseUnit: fhir_types.CodeableConcept | None = None
    netContent: fhir_types.SimpleQuantity | None = None
    association: Annotated[list[InventoryItemAssociation], Field(min_length=1)] | None = None
    characteristic: Annotated[list[InventoryItemCharacteristic], Field(min_length=1)] | None = None
    instance: InventoryItemInstance | None = None
    productReference: fhir_types.Reference | None = None

class InventoryReportInventoryListingItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept | None = None
    quantity: fhir_types.Quantity
    item: fhir_types.CodeableReference
class InventoryReportInventoryListing(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    itemStatus: fhir_types.CodeableConcept | None = None
    countingDateTime: FHIRDateTime | None = None
    item: Annotated[list[InventoryReportInventoryListingItem], Field(min_length=1)] | None = None
class InventoryReport(DomainResourceModel):
    resourceType: Literal['InventoryReport']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'draft', 'entered-in-error', 'requested']
    countType: Literal['difference', 'snapshot']
    operationType: fhir_types.CodeableConcept | None = None
    operationTypeReason: fhir_types.CodeableConcept | None = None
    reportedDateTime: FHIRDateTime
    reporter: fhir_types.Reference | None = None
    reportingPeriod: fhir_types.Period | None = None
    inventoryListing: Annotated[list[InventoryReportInventoryListing], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

class InvoiceParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    role: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class InvoiceLineItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt | None = None
    servicedDate: FHIRDate | None = None
    servicedPeriod: fhir_types.Period | None = None
    chargeItemReference: fhir_types.Reference | None = None
    chargeItemCodeableConcept: fhir_types.CodeableConcept | None = None
    priceComponent: Annotated[list[fhir_types.MonetaryComponent], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'InvoiceLineItem':
        _present = sum(1 for _f in ('servicedDate', 'servicedPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('serviced[x] allows at most one value')
        _present = sum(1 for _f in ('chargeItemReference', 'chargeItemCodeableConcept',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('chargeItem[x] requires exactly one value')
        return self
class Invoice(DomainResourceModel):
    resourceType: Literal['Invoice']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['balanced', 'cancelled', 'draft', 'entered-in-error', 'issued']
    cancelledReason: FHIRString | None = None
    type: fhir_types.CodeableConcept | None = None
    subject: fhir_types.Reference | None = None
    recipient: fhir_types.Reference | None = None
    date: FHIRDateTime | None = None
    creation: FHIRDateTime | None = None
    periodDate: FHIRDate | None = None
    periodPeriod: fhir_types.Period | None = None
    participant: Annotated[list[InvoiceParticipant], Field(min_length=1)] | None = None
    issuer: fhir_types.Reference | None = None
    account: fhir_types.Reference | None = None
    lineItem: Annotated[list[InvoiceLineItem], Field(min_length=1)] | None = None
    totalPriceComponent: Annotated[list[fhir_types.MonetaryComponent], Field(min_length=1)] | None = None
    totalNet: fhir_types.Money | None = None
    totalGross: fhir_types.Money | None = None
    paymentTerms: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Invoice':
        _present = sum(1 for _f in ('periodDate', 'periodPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('period[x] allows at most one value')
        return self

class Library(DomainResourceModel):
    resourceType: Literal['Library']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    subtitle: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    type: fhir_types.CodeableConcept
    subjectCodeableConcept: fhir_types.CodeableConcept | None = None
    subjectReference: fhir_types.Reference | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    usage: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    topic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    parameter: Annotated[list[fhir_types.ParameterDefinition], Field(min_length=1)] | None = None
    dataRequirement: Annotated[list[fhir_types.DataRequirement], Field(min_length=1)] | None = None
    content: Annotated[list[fhir_types.Attachment], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Library':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        _present = sum(1 for _f in ('subjectCodeableConcept', 'subjectReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('subject[x] allows at most one value')
        return self

class LinkageItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['alternate', 'historical', 'source']
    resource: fhir_types.Reference
class Linkage(DomainResourceModel):
    resourceType: Literal['Linkage']
    active: StrictBool | None = None
    author: fhir_types.Reference | None = None
    item: Annotated[list[LinkageItem], Field(min_length=1)]

class ListEntry(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    flag: fhir_types.CodeableConcept | None = None
    deleted: StrictBool | None = None
    date: FHIRDateTime | None = None
    item: fhir_types.Reference
class List(DomainResourceModel):
    resourceType: Literal['List']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['current', 'entered-in-error', 'retired']
    mode: Literal['changes', 'snapshot', 'working']
    title: FHIRString | None = None
    code: fhir_types.CodeableConcept | None = None
    subject: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    encounter: fhir_types.Reference | None = None
    date: FHIRDateTime | None = None
    source: fhir_types.Reference | None = None
    orderedBy: fhir_types.CodeableConcept | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    entry: Annotated[list[ListEntry], Field(min_length=1)] | None = None
    emptyReason: fhir_types.CodeableConcept | None = None

class LocationPosition(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    longitude: FHIRDecimal
    latitude: FHIRDecimal
    altitude: FHIRDecimal | None = None
class Location(DomainResourceModel):
    resourceType: Literal['Location']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'inactive', 'suspended'] | None = None
    operationalStatus: fhir_types.Coding | None = None
    name: FHIRString | None = None
    alias: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    mode: Literal['instance', 'kind'] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    contact: Annotated[list[fhir_types.ExtendedContactDetail], Field(min_length=1)] | None = None
    address: fhir_types.Address | None = None
    form: fhir_types.CodeableConcept | None = None
    position: LocationPosition | None = None
    managingOrganization: fhir_types.Reference | None = None
    partOf: fhir_types.Reference | None = None
    characteristic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    hoursOfOperation: Annotated[list[fhir_types.Availability], Field(min_length=1)] | None = None
    virtualService: Annotated[list[fhir_types.VirtualServiceDetail], Field(min_length=1)] | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class ManufacturedItemDefinitionProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueDate: FHIRDate | None = None
    valueBoolean: StrictBool | None = None
    valueMarkdown: StrictStr | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ManufacturedItemDefinitionProperty':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueQuantity', 'valueDate', 'valueBoolean', 'valueMarkdown', 'valueAttachment', 'valueReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class ManufacturedItemDefinitionComponentConstituent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    amount: Annotated[list[fhir_types.Quantity], Field(min_length=1)] | None = None
    location: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    function: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    hasIngredient: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
class ManufacturedItemDefinitionComponent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    function: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    amount: Annotated[list[fhir_types.Quantity], Field(min_length=1)] | None = None
    constituent: Annotated[list[ManufacturedItemDefinitionComponentConstituent], Field(min_length=1)] | None = None
    property: Annotated[list[ManufacturedItemDefinitionProperty], Field(min_length=1)] | None = None
    component: Annotated[list[ManufacturedItemDefinitionComponent], Field(min_length=1)] | None = None
class ManufacturedItemDefinition(DomainResourceModel):
    resourceType: Literal['ManufacturedItemDefinition']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    name: FHIRString | None = None
    manufacturedDoseForm: fhir_types.CodeableConcept
    unitOfPresentation: fhir_types.CodeableConcept | None = None
    manufacturer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    marketingStatus: Annotated[list[fhir_types.MarketingStatus], Field(min_length=1)] | None = None
    ingredient: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    property: Annotated[list[ManufacturedItemDefinitionProperty], Field(min_length=1)] | None = None
    component: Annotated[list[ManufacturedItemDefinitionComponent], Field(min_length=1)] | None = None

class MeasureTerm(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    definition: StrictStr | None = None
class MeasureGroupPopulation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRString | None = None
    code: fhir_types.CodeableConcept | None = None
    description: StrictStr | None = None
    criteria: fhir_types.Expression | None = None
    groupDefinition: fhir_types.Reference | None = None
    inputPopulationId: FHIRString | None = None
    aggregateMethod: fhir_types.CodeableConcept | None = None
class MeasureGroupStratifierComponent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRString | None = None
    code: fhir_types.CodeableConcept | None = None
    description: StrictStr | None = None
    criteria: fhir_types.Expression | None = None
    groupDefinition: fhir_types.Reference | None = None
class MeasureGroupStratifier(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRString | None = None
    code: fhir_types.CodeableConcept | None = None
    description: StrictStr | None = None
    criteria: fhir_types.Expression | None = None
    groupDefinition: fhir_types.Reference | None = None
    component: Annotated[list[MeasureGroupStratifierComponent], Field(min_length=1)] | None = None
class MeasureGroup(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRString | None = None
    code: fhir_types.CodeableConcept | None = None
    description: StrictStr | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    subjectCodeableConcept: fhir_types.CodeableConcept | None = None
    subjectReference: fhir_types.Reference | None = None
    basis: FHIRCode | None = None
    scoring: fhir_types.CodeableConcept | None = None
    scoringUnit: fhir_types.CodeableConcept | None = None
    rateAggregation: StrictStr | None = None
    improvementNotation: fhir_types.CodeableConcept | None = None
    library: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    population: Annotated[list[MeasureGroupPopulation], Field(min_length=1)] | None = None
    stratifier: Annotated[list[MeasureGroupStratifier], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MeasureGroup':
        _present = sum(1 for _f in ('subjectCodeableConcept', 'subjectReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('subject[x] allows at most one value')
        return self
class MeasureSupplementalData(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRString | None = None
    code: fhir_types.CodeableConcept | None = None
    usage: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    criteria: fhir_types.Expression
class Measure(DomainResourceModel):
    resourceType: Literal['Measure']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    subtitle: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    subjectCodeableConcept: fhir_types.CodeableConcept | None = None
    subjectReference: fhir_types.Reference | None = None
    basis: FHIRCode | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    usage: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    topic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    library: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    disclaimer: StrictStr | None = None
    scoring: fhir_types.CodeableConcept | None = None
    scoringUnit: fhir_types.CodeableConcept | None = None
    compositeScoring: fhir_types.CodeableConcept | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    riskAdjustment: StrictStr | None = None
    rateAggregation: StrictStr | None = None
    rationale: StrictStr | None = None
    clinicalRecommendationStatement: StrictStr | None = None
    improvementNotation: fhir_types.CodeableConcept | None = None
    term: Annotated[list[MeasureTerm], Field(min_length=1)] | None = None
    guidance: StrictStr | None = None
    group: Annotated[list[MeasureGroup], Field(min_length=1)] | None = None
    supplementalData: Annotated[list[MeasureSupplementalData], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Measure':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        _present = sum(1 for _f in ('subjectCodeableConcept', 'subjectReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('subject[x] allows at most one value')
        return self

class MeasureReportGroupPopulation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRString | None = None
    code: fhir_types.CodeableConcept | None = None
    count: FHIRInteger | None = None
    subjectResults: fhir_types.Reference | None = None
    subjectReport: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    subjects: fhir_types.Reference | None = None
class MeasureReportGroupStratifierStratumComponent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRString | None = None
    code: fhir_types.CodeableConcept
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueBoolean: StrictBool | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    valueReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MeasureReportGroupStratifierStratumComponent':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueBoolean', 'valueQuantity', 'valueRange', 'valueReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class MeasureReportGroupStratifierStratumPopulation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRString | None = None
    code: fhir_types.CodeableConcept | None = None
    count: FHIRInteger | None = None
    subjectResults: fhir_types.Reference | None = None
    subjectReport: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    subjects: fhir_types.Reference | None = None
class MeasureReportGroupStratifierStratum(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueBoolean: StrictBool | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    valueReference: fhir_types.Reference | None = None
    component: Annotated[list[MeasureReportGroupStratifierStratumComponent], Field(min_length=1)] | None = None
    population: Annotated[list[MeasureReportGroupStratifierStratumPopulation], Field(min_length=1)] | None = None
    measureScoreQuantity: fhir_types.Quantity | None = None
    measureScoreDateTime: FHIRDateTime | None = None
    measureScoreCodeableConcept: fhir_types.CodeableConcept | None = None
    measureScorePeriod: fhir_types.Period | None = None
    measureScoreRange: fhir_types.Range | None = None
    measureScoreDuration: fhir_types.Duration | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MeasureReportGroupStratifierStratum':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueBoolean', 'valueQuantity', 'valueRange', 'valueReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        _present = sum(1 for _f in ('measureScoreQuantity', 'measureScoreDateTime', 'measureScoreCodeableConcept', 'measureScorePeriod', 'measureScoreRange', 'measureScoreDuration',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('measureScore[x] allows at most one value')
        return self
class MeasureReportGroupStratifier(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRString | None = None
    code: fhir_types.CodeableConcept | None = None
    stratum: Annotated[list[MeasureReportGroupStratifierStratum], Field(min_length=1)] | None = None
class MeasureReportGroup(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRString | None = None
    code: fhir_types.CodeableConcept | None = None
    subject: fhir_types.Reference | None = None
    population: Annotated[list[MeasureReportGroupPopulation], Field(min_length=1)] | None = None
    measureScoreQuantity: fhir_types.Quantity | None = None
    measureScoreDateTime: FHIRDateTime | None = None
    measureScoreCodeableConcept: fhir_types.CodeableConcept | None = None
    measureScorePeriod: fhir_types.Period | None = None
    measureScoreRange: fhir_types.Range | None = None
    measureScoreDuration: fhir_types.Duration | None = None
    stratifier: Annotated[list[MeasureReportGroupStratifier], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MeasureReportGroup':
        _present = sum(1 for _f in ('measureScoreQuantity', 'measureScoreDateTime', 'measureScoreCodeableConcept', 'measureScorePeriod', 'measureScoreRange', 'measureScoreDuration',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('measureScore[x] allows at most one value')
        return self
class MeasureReport(DomainResourceModel):
    resourceType: Literal['MeasureReport']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['complete', 'error', 'pending']
    type: Literal['data-exchange', 'individual', 'subject-list', 'summary']
    dataUpdateType: Literal['incremental', 'snapshot'] | None = None
    measure: StrictStr | None = None
    subject: fhir_types.Reference | None = None
    date: FHIRDateTime | None = None
    reporter: fhir_types.Reference | None = None
    reportingVendor: fhir_types.Reference | None = None
    location: fhir_types.Reference | None = None
    period: fhir_types.Period
    inputParameters: fhir_types.Reference | None = None
    scoring: fhir_types.CodeableConcept | None = None
    improvementNotation: fhir_types.CodeableConcept | None = None
    group: Annotated[list[MeasureReportGroup], Field(min_length=1)] | None = None
    supplementalData: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    evaluatedResource: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class MedicationIngredient(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    item: fhir_types.CodeableReference
    isActive: StrictBool | None = None
    strengthRatio: fhir_types.Ratio | None = None
    strengthCodeableConcept: fhir_types.CodeableConcept | None = None
    strengthQuantity: fhir_types.Quantity | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationIngredient':
        _present = sum(1 for _f in ('strengthRatio', 'strengthCodeableConcept', 'strengthQuantity',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('strength[x] allows at most one value')
        return self
class MedicationBatch(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    lotNumber: FHIRString | None = None
    expirationDate: FHIRDateTime | None = None
class Medication(DomainResourceModel):
    resourceType: Literal['Medication']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    status: Literal['active', 'entered-in-error', 'inactive'] | None = None
    marketingAuthorizationHolder: fhir_types.Reference | None = None
    doseForm: fhir_types.CodeableConcept | None = None
    totalVolume: fhir_types.Quantity | None = None
    ingredient: Annotated[list[MedicationIngredient], Field(min_length=1)] | None = None
    batch: MedicationBatch | None = None
    definition: fhir_types.Reference | None = None

class MedicationAdministrationPerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.CodeableReference
class MedicationAdministrationDosage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    text: FHIRString | None = None
    site: fhir_types.CodeableConcept | None = None
    route: fhir_types.CodeableConcept | None = None
    method: fhir_types.CodeableConcept | None = None
    dose: fhir_types.SimpleQuantity | None = None
    rateRatio: fhir_types.Ratio | None = None
    rateQuantity: fhir_types.SimpleQuantity | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationAdministrationDosage':
        _present = sum(1 for _f in ('rateRatio', 'rateQuantity',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('rate[x] allows at most one value')
        return self
class MedicationAdministration(DomainResourceModel):
    resourceType: Literal['MedicationAdministration']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['completed', 'entered-in-error', 'in-progress', 'not-done', 'on-hold', 'stopped', 'unknown']
    statusReason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    medication: fhir_types.CodeableReference
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    supportingInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    occurenceDateTime: FHIRDateTime | None = None
    occurencePeriod: fhir_types.Period | None = None
    occurenceTiming: fhir_types.Timing | None = None
    recorded: FHIRDateTime | None = None
    isSubPotent: StrictBool | None = None
    subPotentReason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    performer: Annotated[list[MedicationAdministrationPerformer], Field(min_length=1)] | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    request: fhir_types.Reference | None = None
    device: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    dosage: MedicationAdministrationDosage | None = None
    eventHistory: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationAdministration':
        _present = sum(1 for _f in ('occurenceDateTime', 'occurencePeriod', 'occurenceTiming',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('occurence[x] requires exactly one value')
        return self

class MedicationDispensePerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class MedicationDispenseSubstitution(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    wasSubstituted: StrictBool
    type: fhir_types.CodeableConcept | None = None
    reason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    responsibleParty: fhir_types.Reference | None = None
class MedicationDispense(DomainResourceModel):
    resourceType: Literal['MedicationDispense']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['cancelled', 'completed', 'declined', 'entered-in-error', 'in-progress', 'on-hold', 'preparation', 'stopped', 'unknown']
    notPerformedReason: fhir_types.CodeableReference | None = None
    statusChanged: FHIRDateTime | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    medication: fhir_types.CodeableReference
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    supportingInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    performer: Annotated[list[MedicationDispensePerformer], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    authorizingPrescription: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    daysSupply: fhir_types.SimpleQuantity | None = None
    recorded: FHIRDateTime | None = None
    whenPrepared: FHIRDateTime | None = None
    whenHandedOver: FHIRDateTime | None = None
    destination: fhir_types.Reference | None = None
    receiver: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    renderedDosageInstruction: StrictStr | None = None
    dosageInstruction: Annotated[list[fhir_types.Dosage], Field(min_length=1)] | None = None
    substitution: MedicationDispenseSubstitution | None = None
    eventHistory: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class MedicationKnowledgeRelatedMedicationKnowledge(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    reference: Annotated[list[fhir_types.Reference], Field(min_length=1)]
class MedicationKnowledgeMonograph(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    source: fhir_types.Reference | None = None
class MedicationKnowledgeCost(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    effectiveDate: Annotated[list[fhir_types.Period], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    source: FHIRString | None = None
    costMoney: fhir_types.Money | None = None
    costCodeableConcept: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationKnowledgeCost':
        _present = sum(1 for _f in ('costMoney', 'costCodeableConcept',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('cost[x] requires exactly one value')
        return self
class MedicationKnowledgeMonitoringProgram(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    name: FHIRString | None = None
class MedicationKnowledgeIndicationGuidelineDosingGuidelineDosage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    dosage: Annotated[list[fhir_types.Dosage], Field(min_length=1)]
class MedicationKnowledgeIndicationGuidelineDosingGuidelinePatientCharacteristic(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationKnowledgeIndicationGuidelineDosingGuidelinePatientCharacteristic':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueQuantity', 'valueRange',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class MedicationKnowledgeIndicationGuidelineDosingGuideline(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    treatmentIntent: fhir_types.CodeableConcept | None = None
    dosage: Annotated[list[MedicationKnowledgeIndicationGuidelineDosingGuidelineDosage], Field(min_length=1)] | None = None
    administrationTreatment: fhir_types.CodeableConcept | None = None
    patientCharacteristic: Annotated[list[MedicationKnowledgeIndicationGuidelineDosingGuidelinePatientCharacteristic], Field(min_length=1)] | None = None
class MedicationKnowledgeIndicationGuideline(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    indication: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    dosingGuideline: Annotated[list[MedicationKnowledgeIndicationGuidelineDosingGuideline], Field(min_length=1)] | None = None
class MedicationKnowledgeMedicineClassification(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    sourceString: FHIRString | None = None
    sourceUri: StrictStr | None = None
    classification: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationKnowledgeMedicineClassification':
        _present = sum(1 for _f in ('sourceString', 'sourceUri',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('source[x] allows at most one value')
        return self
class MedicationKnowledgePackaging(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    cost: Annotated[list[MedicationKnowledgeCost], Field(min_length=1)] | None = None
    packagedProduct: fhir_types.Reference | None = None
class MedicationKnowledgeStorageGuidelineEnvironmentalSetting(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationKnowledgeStorageGuidelineEnvironmentalSetting':
        _present = sum(1 for _f in ('valueQuantity', 'valueRange', 'valueCodeableConcept',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class MedicationKnowledgeStorageGuideline(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    reference: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    stabilityDuration: fhir_types.Duration | None = None
    environmentalSetting: Annotated[list[MedicationKnowledgeStorageGuidelineEnvironmentalSetting], Field(min_length=1)] | None = None
class MedicationKnowledgeRegulatorySubstitution(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    allowed: StrictBool
class MedicationKnowledgeRegulatoryMaxDispense(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity
    period: fhir_types.Duration | None = None
class MedicationKnowledgeRegulatory(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    regulatoryAuthority: fhir_types.Reference
    substitution: Annotated[list[MedicationKnowledgeRegulatorySubstitution], Field(min_length=1)] | None = None
    schedule: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    maxDispense: MedicationKnowledgeRegulatoryMaxDispense | None = None
class MedicationKnowledgeDefinitionalIngredient(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    item: fhir_types.CodeableReference
    type: fhir_types.CodeableConcept | None = None
    strengthRatio: fhir_types.Ratio | None = None
    strengthCodeableConcept: fhir_types.CodeableConcept | None = None
    strengthQuantity: fhir_types.Quantity | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationKnowledgeDefinitionalIngredient':
        _present = sum(1 for _f in ('strengthRatio', 'strengthCodeableConcept', 'strengthQuantity',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('strength[x] allows at most one value')
        return self
class MedicationKnowledgeDefinitionalDrugCharacteristic(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueString: FHIRString | None = None
    valueQuantity: fhir_types.SimpleQuantity | None = None
    valueBase64Binary: StrictStr | None = None
    valueAttachment: fhir_types.Attachment | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationKnowledgeDefinitionalDrugCharacteristic':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueString', 'valueQuantity', 'valueBase64Binary', 'valueAttachment',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class MedicationKnowledgeDefinitional(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    definition: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    doseForm: fhir_types.CodeableConcept | None = None
    intendedRoute: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    ingredient: Annotated[list[MedicationKnowledgeDefinitionalIngredient], Field(min_length=1)] | None = None
    drugCharacteristic: Annotated[list[MedicationKnowledgeDefinitionalDrugCharacteristic], Field(min_length=1)] | None = None
class MedicationKnowledge(DomainResourceModel):
    resourceType: Literal['MedicationKnowledge']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    status: Literal['active', 'entered-in-error', 'inactive'] | None = None
    author: fhir_types.Reference | None = None
    intendedJurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    name: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    relatedMedicationKnowledge: Annotated[list[MedicationKnowledgeRelatedMedicationKnowledge], Field(min_length=1)] | None = None
    associatedMedication: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    productType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    monograph: Annotated[list[MedicationKnowledgeMonograph], Field(min_length=1)] | None = None
    preparationInstruction: StrictStr | None = None
    cost: Annotated[list[MedicationKnowledgeCost], Field(min_length=1)] | None = None
    monitoringProgram: Annotated[list[MedicationKnowledgeMonitoringProgram], Field(min_length=1)] | None = None
    indicationGuideline: Annotated[list[MedicationKnowledgeIndicationGuideline], Field(min_length=1)] | None = None
    medicineClassification: Annotated[list[MedicationKnowledgeMedicineClassification], Field(min_length=1)] | None = None
    packaging: Annotated[list[MedicationKnowledgePackaging], Field(min_length=1)] | None = None
    clinicalUseIssue: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    storageGuideline: Annotated[list[MedicationKnowledgeStorageGuideline], Field(min_length=1)] | None = None
    regulatory: Annotated[list[MedicationKnowledgeRegulatory], Field(min_length=1)] | None = None
    definitional: MedicationKnowledgeDefinitional | None = None

class MedicationRequestDispenseRequestInitialFill(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    duration: fhir_types.Duration | None = None
class MedicationRequestDispenseRequest(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    initialFill: MedicationRequestDispenseRequestInitialFill | None = None
    dispenseInterval: fhir_types.Duration | None = None
    validityPeriod: fhir_types.Period | None = None
    numberOfRepeatsAllowed: FHIRUnsignedInt | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    expectedSupplyDuration: fhir_types.Duration | None = None
    dispenser: fhir_types.Reference | None = None
    dispenserInstruction: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    doseAdministrationAid: fhir_types.CodeableConcept | None = None
class MedicationRequestSubstitution(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    allowedBoolean: StrictBool | None = None
    allowedCodeableConcept: fhir_types.CodeableConcept | None = None
    reason: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationRequestSubstitution':
        _present = sum(1 for _f in ('allowedBoolean', 'allowedCodeableConcept',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('allowed[x] requires exactly one value')
        return self
class MedicationRequest(DomainResourceModel):
    resourceType: Literal['MedicationRequest']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    priorPrescription: fhir_types.Reference | None = None
    groupIdentifier: fhir_types.Identifier | None = None
    status: Literal['active', 'cancelled', 'completed', 'draft', 'ended', 'entered-in-error', 'on-hold', 'stopped', 'unknown']
    statusReason: fhir_types.CodeableConcept | None = None
    statusChanged: FHIRDateTime | None = None
    intent: Literal['filler-order', 'instance-order', 'option', 'order', 'original-order', 'plan', 'proposal', 'reflex-order']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    doNotPerform: StrictBool | None = None
    medication: fhir_types.CodeableReference
    subject: fhir_types.Reference
    informationSource: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    encounter: fhir_types.Reference | None = None
    supportingInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    authoredOn: FHIRDateTime | None = None
    requester: fhir_types.Reference | None = None
    reported: StrictBool | None = None
    performerType: fhir_types.CodeableConcept | None = None
    performer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    device: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    recorder: fhir_types.Reference | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    courseOfTherapyType: fhir_types.CodeableConcept | None = None
    insurance: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    renderedDosageInstruction: StrictStr | None = None
    effectiveDosePeriod: fhir_types.Period | None = None
    dosageInstruction: Annotated[list[fhir_types.Dosage], Field(min_length=1)] | None = None
    dispenseRequest: MedicationRequestDispenseRequest | None = None
    substitution: MedicationRequestSubstitution | None = None
    eventHistory: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class MedicationStatementAdherence(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    reason: fhir_types.CodeableConcept | None = None
class MedicationStatement(DomainResourceModel):
    resourceType: Literal['MedicationStatement']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['draft', 'entered-in-error', 'recorded']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    medication: fhir_types.CodeableReference
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    effectiveDateTime: FHIRDateTime | None = None
    effectivePeriod: fhir_types.Period | None = None
    effectiveTiming: fhir_types.Timing | None = None
    dateAsserted: FHIRDateTime | None = None
    informationSource: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    derivedFrom: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    relatedClinicalInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    renderedDosageInstruction: StrictStr | None = None
    dosage: Annotated[list[fhir_types.Dosage], Field(min_length=1)] | None = None
    adherence: MedicationStatementAdherence | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationStatement':
        _present = sum(1 for _f in ('effectiveDateTime', 'effectivePeriod', 'effectiveTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('effective[x] allows at most one value')
        return self

class MedicinalProductDefinitionContact(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    contact: fhir_types.Reference
class MedicinalProductDefinitionNamePart(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    part: FHIRString
    type: fhir_types.CodeableConcept
class MedicinalProductDefinitionNameUsage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    country: fhir_types.CodeableConcept
    jurisdiction: fhir_types.CodeableConcept | None = None
    language: fhir_types.CodeableConcept
class MedicinalProductDefinitionName(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    productName: FHIRString
    type: fhir_types.CodeableConcept | None = None
    part: Annotated[list[MedicinalProductDefinitionNamePart], Field(min_length=1)] | None = None
    usage: Annotated[list[MedicinalProductDefinitionNameUsage], Field(min_length=1)] | None = None
class MedicinalProductDefinitionCrossReference(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    product: fhir_types.CodeableReference
    type: fhir_types.CodeableConcept | None = None
class MedicinalProductDefinitionOperation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableReference | None = None
    effectiveDate: fhir_types.Period | None = None
    organization: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    confidentialityIndicator: fhir_types.CodeableConcept | None = None
class MedicinalProductDefinitionCharacteristic(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueMarkdown: StrictStr | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueInteger: FHIRInteger | None = None
    valueDate: FHIRDate | None = None
    valueBoolean: StrictBool | None = None
    valueAttachment: fhir_types.Attachment | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicinalProductDefinitionCharacteristic':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueMarkdown', 'valueQuantity', 'valueInteger', 'valueDate', 'valueBoolean', 'valueAttachment',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class MedicinalProductDefinition(DomainResourceModel):
    resourceType: Literal['MedicinalProductDefinition']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    domain: fhir_types.CodeableConcept | None = None
    version: FHIRString | None = None
    status: fhir_types.CodeableConcept | None = None
    statusDate: FHIRDateTime | None = None
    description: StrictStr | None = None
    combinedPharmaceuticalDoseForm: fhir_types.CodeableConcept | None = None
    route: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    indication: StrictStr | None = None
    legalStatusOfSupply: fhir_types.CodeableConcept | None = None
    additionalMonitoringIndicator: fhir_types.CodeableConcept | None = None
    specialMeasures: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    pediatricUseIndicator: fhir_types.CodeableConcept | None = None
    classification: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    marketingStatus: Annotated[list[fhir_types.MarketingStatus], Field(min_length=1)] | None = None
    packagedMedicinalProduct: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    comprisedOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    ingredient: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    impurity: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    attachedDocument: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    masterFile: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    contact: Annotated[list[MedicinalProductDefinitionContact], Field(min_length=1)] | None = None
    clinicalTrial: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    code: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    name: Annotated[list[MedicinalProductDefinitionName], Field(min_length=1)]
    crossReference: Annotated[list[MedicinalProductDefinitionCrossReference], Field(min_length=1)] | None = None
    operation: Annotated[list[MedicinalProductDefinitionOperation], Field(min_length=1)] | None = None
    characteristic: Annotated[list[MedicinalProductDefinitionCharacteristic], Field(min_length=1)] | None = None

class MessageDefinitionFocus(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    profile: StrictStr | None = None
    min: FHIRUnsignedInt
    max: FHIRString | None = None
class MessageDefinitionAllowedResponse(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    message: StrictStr
    situation: StrictStr | None = None
class MessageDefinition(DomainResourceModel):
    resourceType: Literal['MessageDefinition']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    replaces: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    base: StrictStr | None = None
    parent: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    eventCoding: fhir_types.Coding | None = None
    eventUri: StrictStr | None = None
    category: Literal['consequence', 'currency', 'notification'] | None = None
    focus: Annotated[list[MessageDefinitionFocus], Field(min_length=1)] | None = None
    responseRequired: Literal['always', 'never', 'on-error', 'on-success'] | None = None
    allowedResponse: Annotated[list[MessageDefinitionAllowedResponse], Field(min_length=1)] | None = None
    graph: StrictStr | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MessageDefinition':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        _present = sum(1 for _f in ('eventCoding', 'eventUri',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('event[x] requires exactly one value')
        return self

class MessageHeaderDestination(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    endpointUrl: StrictStr | None = None
    endpointReference: fhir_types.Reference | None = None
    name: FHIRString | None = None
    target: fhir_types.Reference | None = None
    receiver: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MessageHeaderDestination':
        _present = sum(1 for _f in ('endpointUrl', 'endpointReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('endpoint[x] allows at most one value')
        return self
class MessageHeaderSource(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    endpointUrl: StrictStr | None = None
    endpointReference: fhir_types.Reference | None = None
    name: FHIRString | None = None
    software: FHIRString | None = None
    version: FHIRString | None = None
    contact: fhir_types.ContactPoint | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MessageHeaderSource':
        _present = sum(1 for _f in ('endpointUrl', 'endpointReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('endpoint[x] allows at most one value')
        return self
class MessageHeaderResponse(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: fhir_types.Identifier
    code: Literal['fatal-error', 'ok', 'transient-error']
    details: fhir_types.Reference | None = None
class MessageHeader(DomainResourceModel):
    resourceType: Literal['MessageHeader']
    eventCoding: fhir_types.Coding | None = None
    eventCanonical: StrictStr | None = None
    destination: Annotated[list[MessageHeaderDestination], Field(min_length=1)] | None = None
    sender: fhir_types.Reference | None = None
    author: fhir_types.Reference | None = None
    source: MessageHeaderSource
    responsible: fhir_types.Reference | None = None
    reason: fhir_types.CodeableConcept | None = None
    response: MessageHeaderResponse | None = None
    focus: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    definition: StrictStr | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MessageHeader':
        _present = sum(1 for _f in ('eventCoding', 'eventCanonical',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('event[x] requires exactly one value')
        return self

class MolecularSequenceRelativeStartingSequence(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    genomeAssembly: fhir_types.CodeableConcept | None = None
    chromosome: fhir_types.CodeableConcept | None = None
    sequenceCodeableConcept: fhir_types.CodeableConcept | None = None
    sequenceString: FHIRString | None = None
    sequenceReference: fhir_types.Reference | None = None
    windowStart: FHIRInteger | None = None
    windowEnd: FHIRInteger | None = None
    orientation: Literal['antisense', 'sense'] | None = None
    strand: Literal['crick', 'watson'] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MolecularSequenceRelativeStartingSequence':
        _present = sum(1 for _f in ('sequenceCodeableConcept', 'sequenceString', 'sequenceReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('sequence[x] allows at most one value')
        return self
class MolecularSequenceRelativeEdit(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    start: FHIRInteger | None = None
    end: FHIRInteger | None = None
    replacementSequence: FHIRString | None = None
    replacedSequence: FHIRString | None = None
class MolecularSequenceRelative(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    coordinateSystem: fhir_types.CodeableConcept
    ordinalPosition: FHIRInteger | None = None
    sequenceRange: fhir_types.Range | None = None
    startingSequence: MolecularSequenceRelativeStartingSequence | None = None
    edit: Annotated[list[MolecularSequenceRelativeEdit], Field(min_length=1)] | None = None
class MolecularSequence(DomainResourceModel):
    resourceType: Literal['MolecularSequence']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    type: Literal['aa', 'dna', 'rna'] | None = None
    subject: fhir_types.Reference | None = None
    focus: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    specimen: fhir_types.Reference | None = None
    device: fhir_types.Reference | None = None
    performer: fhir_types.Reference | None = None
    literal: FHIRString | None = None
    formatted: Annotated[list[fhir_types.Attachment], Field(min_length=1)] | None = None
    relative: Annotated[list[MolecularSequenceRelative], Field(min_length=1)] | None = None

class NamingSystemUniqueId(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['iri-stem', 'oid', 'other', 'uri', 'uuid', 'v2csmnemonic']
    value: FHIRString
    preferred: StrictBool | None = None
    comment: FHIRString | None = None
    period: fhir_types.Period | None = None
    authoritative: StrictBool | None = None
class NamingSystem(DomainResourceModel):
    resourceType: Literal['NamingSystem']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    kind: Literal['codesystem', 'identifier', 'root']
    experimental: StrictBool | None = None
    date: FHIRDateTime
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    responsible: FHIRString | None = None
    type: fhir_types.CodeableConcept | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    topic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    usage: FHIRString | None = None
    uniqueId: Annotated[list[NamingSystemUniqueId], Field(min_length=1)]

    @model_validator(mode='after')
    def _check_choices(self) -> 'NamingSystem':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class NutritionIntakeConsumedItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    nutritionProduct: fhir_types.CodeableReference
    schedule: fhir_types.Timing | None = None
    amount: fhir_types.SimpleQuantity | None = None
    rate: fhir_types.SimpleQuantity | None = None
    notConsumed: StrictBool | None = None
    notConsumedReason: fhir_types.CodeableConcept | None = None
class NutritionIntakeIngredientLabel(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    nutrient: fhir_types.CodeableReference
    amount: fhir_types.SimpleQuantity
class NutritionIntakePerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class NutritionIntake(DomainResourceModel):
    resourceType: Literal['NutritionIntake']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiatesUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['completed', 'entered-in-error', 'in-progress', 'not-done', 'on-hold', 'preparation', 'stopped', 'unknown']
    statusReason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrencePeriod: fhir_types.Period | None = None
    recorded: FHIRDateTime | None = None
    reportedBoolean: StrictBool | None = None
    reportedReference: fhir_types.Reference | None = None
    consumedItem: Annotated[list[NutritionIntakeConsumedItem], Field(min_length=1)]
    ingredientLabel: Annotated[list[NutritionIntakeIngredientLabel], Field(min_length=1)] | None = None
    performer: Annotated[list[NutritionIntakePerformer], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    derivedFrom: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'NutritionIntake':
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrencePeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurrence[x] allows at most one value')
        _present = sum(1 for _f in ('reportedBoolean', 'reportedReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('reported[x] allows at most one value')
        return self

class NutritionOrderOralDietSchedule(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    timing: Annotated[list[fhir_types.Timing], Field(min_length=1)] | None = None
    asNeeded: StrictBool | None = None
    asNeededFor: fhir_types.CodeableConcept | None = None
class NutritionOrderOralDietNutrient(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifier: fhir_types.CodeableConcept | None = None
    amount: fhir_types.SimpleQuantity | None = None
class NutritionOrderOralDietTexture(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifier: fhir_types.CodeableConcept | None = None
    foodType: fhir_types.CodeableConcept | None = None
class NutritionOrderOralDiet(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    schedule: NutritionOrderOralDietSchedule | None = None
    nutrient: Annotated[list[NutritionOrderOralDietNutrient], Field(min_length=1)] | None = None
    texture: Annotated[list[NutritionOrderOralDietTexture], Field(min_length=1)] | None = None
    fluidConsistencyType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    instruction: FHIRString | None = None
class NutritionOrderSupplementSchedule(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    timing: Annotated[list[fhir_types.Timing], Field(min_length=1)] | None = None
    asNeeded: StrictBool | None = None
    asNeededFor: fhir_types.CodeableConcept | None = None
class NutritionOrderSupplement(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableReference | None = None
    productName: FHIRString | None = None
    schedule: NutritionOrderSupplementSchedule | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    instruction: FHIRString | None = None
class NutritionOrderEnteralFormulaAdditive(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableReference | None = None
    productName: FHIRString | None = None
    quantity: fhir_types.SimpleQuantity | None = None
class NutritionOrderEnteralFormulaAdministrationSchedule(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    timing: Annotated[list[fhir_types.Timing], Field(min_length=1)] | None = None
    asNeeded: StrictBool | None = None
    asNeededFor: fhir_types.CodeableConcept | None = None
class NutritionOrderEnteralFormulaAdministration(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    schedule: NutritionOrderEnteralFormulaAdministrationSchedule | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    rateQuantity: fhir_types.SimpleQuantity | None = None
    rateRatio: fhir_types.Ratio | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'NutritionOrderEnteralFormulaAdministration':
        _present = sum(1 for _f in ('rateQuantity', 'rateRatio',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('rate[x] allows at most one value')
        return self
class NutritionOrderEnteralFormula(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    baseFormulaType: fhir_types.CodeableReference | None = None
    baseFormulaProductName: FHIRString | None = None
    deliveryDevice: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    additive: Annotated[list[NutritionOrderEnteralFormulaAdditive], Field(min_length=1)] | None = None
    caloricDensity: fhir_types.SimpleQuantity | None = None
    routeOfAdministration: fhir_types.CodeableConcept | None = None
    administration: Annotated[list[NutritionOrderEnteralFormulaAdministration], Field(min_length=1)] | None = None
    maxVolumeToDeliver: fhir_types.SimpleQuantity | None = None
    administrationInstruction: StrictStr | None = None
class NutritionOrder(DomainResourceModel):
    resourceType: Literal['NutritionOrder']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiatesUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiates: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    groupIdentifier: fhir_types.Identifier | None = None
    status: Literal['active', 'completed', 'draft', 'entered-in-error', 'on-hold', 'revoked', 'unknown']
    intent: Literal['directive', 'filler-order', 'instance-order', 'option', 'order', 'original-order', 'plan', 'proposal', 'reflex-order']
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    supportingInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    dateTime: FHIRDateTime
    orderer: fhir_types.Reference | None = None
    performer: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    allergyIntolerance: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    foodPreferenceModifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    excludeFoodModifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    outsideFoodAllowed: StrictBool | None = None
    oralDiet: NutritionOrderOralDiet | None = None
    supplement: Annotated[list[NutritionOrderSupplement], Field(min_length=1)] | None = None
    enteralFormula: NutritionOrderEnteralFormula | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

class NutritionProductNutrient(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    item: fhir_types.CodeableReference | None = None
    amount: Annotated[list[fhir_types.Ratio], Field(min_length=1)] | None = None
class NutritionProductIngredient(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    item: fhir_types.CodeableReference
    amount: Annotated[list[fhir_types.Ratio], Field(min_length=1)] | None = None
class NutritionProductCharacteristic(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueString: FHIRString | None = None
    valueQuantity: fhir_types.SimpleQuantity | None = None
    valueBase64Binary: StrictStr | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueBoolean: StrictBool | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'NutritionProductCharacteristic':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueString', 'valueQuantity', 'valueBase64Binary', 'valueAttachment', 'valueBoolean',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class NutritionProductInstance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    lotNumber: FHIRString | None = None
    expiry: FHIRDateTime | None = None
    useBy: FHIRDateTime | None = None
    biologicalSourceEvent: fhir_types.Identifier | None = None
class NutritionProduct(DomainResourceModel):
    resourceType: Literal['NutritionProduct']
    code: fhir_types.CodeableConcept | None = None
    status: Literal['active', 'entered-in-error', 'inactive']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    manufacturer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    nutrient: Annotated[list[NutritionProductNutrient], Field(min_length=1)] | None = None
    ingredient: Annotated[list[NutritionProductIngredient], Field(min_length=1)] | None = None
    knownAllergen: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    characteristic: Annotated[list[NutritionProductCharacteristic], Field(min_length=1)] | None = None
    instance: Annotated[list[NutritionProductInstance], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

class ObservationTriggeredBy(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    observation: fhir_types.Reference
    type: Literal['re-run', 'reflex', 'repeat']
    reason: FHIRString | None = None
class ObservationReferenceRange(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    low: fhir_types.SimpleQuantity | None = None
    high: fhir_types.SimpleQuantity | None = None
    normalValue: fhir_types.CodeableConcept | None = None
    type: fhir_types.CodeableConcept | None = None
    appliesTo: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    age: fhir_types.Range | None = None
    text: StrictStr | None = None
class ObservationComponent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    valueQuantity: fhir_types.Quantity | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueString: FHIRString | None = None
    valueBoolean: StrictBool | None = None
    valueInteger: FHIRInteger | None = None
    valueRange: fhir_types.Range | None = None
    valueRatio: fhir_types.Ratio | None = None
    valueSampledData: fhir_types.SampledData | None = None
    valueTime: FHIRTime | None = None
    valueDateTime: FHIRDateTime | None = None
    valuePeriod: fhir_types.Period | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueReference: fhir_types.Reference | None = None
    dataAbsentReason: fhir_types.CodeableConcept | None = None
    interpretation: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    referenceRange: Annotated[list[ObservationReferenceRange], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ObservationComponent':
        _present = sum(1 for _f in ('valueQuantity', 'valueCodeableConcept', 'valueString', 'valueBoolean', 'valueInteger', 'valueRange', 'valueRatio', 'valueSampledData', 'valueTime', 'valueDateTime', 'valuePeriod', 'valueAttachment', 'valueReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class Observation(DomainResourceModel):
    resourceType: Literal['Observation']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: StrictStr | None = None
    instantiatesReference: fhir_types.Reference | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    triggeredBy: Annotated[list[ObservationTriggeredBy], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['amended', 'cancelled', 'corrected', 'entered-in-error', 'final', 'preliminary', 'registered', 'unknown']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    subject: fhir_types.Reference | None = None
    focus: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    encounter: fhir_types.Reference | None = None
    effectiveDateTime: FHIRDateTime | None = None
    effectivePeriod: fhir_types.Period | None = None
    effectiveTiming: fhir_types.Timing | None = None
    effectiveInstant: FHIRInstant | None = None
    issued: FHIRInstant | None = None
    performer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueString: FHIRString | None = None
    valueBoolean: StrictBool | None = None
    valueInteger: FHIRInteger | None = None
    valueRange: fhir_types.Range | None = None
    valueRatio: fhir_types.Ratio | None = None
    valueSampledData: fhir_types.SampledData | None = None
    valueTime: FHIRTime | None = None
    valueDateTime: FHIRDateTime | None = None
    valuePeriod: fhir_types.Period | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueReference: fhir_types.Reference | None = None
    dataAbsentReason: fhir_types.CodeableConcept | None = None
    interpretation: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    bodySite: fhir_types.CodeableConcept | None = None
    bodyStructure: fhir_types.Reference | None = None
    method: fhir_types.CodeableConcept | None = None
    specimen: fhir_types.Reference | None = None
    device: fhir_types.Reference | None = None
    referenceRange: Annotated[list[ObservationReferenceRange], Field(min_length=1)] | None = None
    hasMember: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    derivedFrom: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    component: Annotated[list[ObservationComponent], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Observation':
        _present = sum(1 for _f in ('instantiatesCanonical', 'instantiatesReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('instantiates[x] allows at most one value')
        _present = sum(1 for _f in ('effectiveDateTime', 'effectivePeriod', 'effectiveTiming', 'effectiveInstant',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('effective[x] allows at most one value')
        _present = sum(1 for _f in ('valueQuantity', 'valueCodeableConcept', 'valueString', 'valueBoolean', 'valueInteger', 'valueRange', 'valueRatio', 'valueSampledData', 'valueTime', 'valueDateTime', 'valuePeriod', 'valueAttachment', 'valueReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self

class ObservationDefinitionQualifiedValue(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    context: fhir_types.CodeableConcept | None = None
    appliesTo: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    gender: Literal['female', 'male', 'other', 'unknown'] | None = None
    age: fhir_types.Range | None = None
    gestationalAge: fhir_types.Range | None = None
    condition: FHIRString | None = None
    rangeCategory: Literal['absolute', 'critical', 'reference'] | None = None
    range: fhir_types.Range | None = None
    validCodedValueSet: StrictStr | None = None
    normalCodedValueSet: StrictStr | None = None
    abnormalCodedValueSet: StrictStr | None = None
    criticalCodedValueSet: StrictStr | None = None
class ObservationDefinitionComponent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    permittedDataType: Annotated[list[Literal['CodeableConcept', 'Period', 'Quantity', 'Range', 'Ratio', 'SampledData', 'boolean', 'dateTime', 'integer', 'string', 'time']], Field(min_length=1)] | None = None
    permittedUnit: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    qualifiedValue: Annotated[list[ObservationDefinitionQualifiedValue], Field(min_length=1)] | None = None
class ObservationDefinition(DomainResourceModel):
    resourceType: Literal['ObservationDefinition']
    url: StrictStr | None = None
    identifier: fhir_types.Identifier | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    derivedFromCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    derivedFromUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    subject: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    performerType: fhir_types.CodeableConcept | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    permittedDataType: Annotated[list[Literal['CodeableConcept', 'Period', 'Quantity', 'Range', 'Ratio', 'SampledData', 'boolean', 'dateTime', 'integer', 'string', 'time']], Field(min_length=1)] | None = None
    multipleResultsAllowed: StrictBool | None = None
    bodySite: fhir_types.CodeableConcept | None = None
    method: fhir_types.CodeableConcept | None = None
    specimen: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    device: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    preferredReportName: FHIRString | None = None
    permittedUnit: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    qualifiedValue: Annotated[list[ObservationDefinitionQualifiedValue], Field(min_length=1)] | None = None
    hasMember: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    component: Annotated[list[ObservationDefinitionComponent], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ObservationDefinition':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class OperationDefinitionParameterBinding(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    strength: Literal['example', 'extensible', 'preferred', 'required']
    valueSet: StrictStr
class OperationDefinitionParameterReferencedFrom(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    source: FHIRString
    sourceId: FHIRString | None = None
class OperationDefinitionParameter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRCode
    use: Literal['in', 'out']
    scope: Annotated[list[Literal['instance', 'system', 'type']], Field(min_length=1)] | None = None
    min: FHIRInteger
    max: FHIRString
    documentation: StrictStr | None = None
    type: FHIRCode | None = None
    allowedType: Annotated[list[FHIRCode], Field(min_length=1)] | None = None
    targetProfile: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    searchType: Literal['composite', 'date', 'number', 'quantity', 'reference', 'special', 'string', 'token', 'uri'] | None = None
    binding: OperationDefinitionParameterBinding | None = None
    referencedFrom: Annotated[list[OperationDefinitionParameterReferencedFrom], Field(min_length=1)] | None = None
    part: Annotated[list[OperationDefinitionParameter], Field(min_length=1)] | None = None
class OperationDefinitionOverload(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    parameterName: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    comment: FHIRString | None = None
class OperationDefinition(DomainResourceModel):
    resourceType: Literal['OperationDefinition']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    kind: Literal['operation', 'query']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    affectsState: StrictBool | None = None
    code: FHIRCode
    comment: StrictStr | None = None
    base: StrictStr | None = None
    resource: Annotated[list[FHIRCode], Field(min_length=1)] | None = None
    system: StrictBool
    type: StrictBool
    instance: StrictBool
    inputProfile: StrictStr | None = None
    outputProfile: StrictStr | None = None
    parameter: Annotated[list[OperationDefinitionParameter], Field(min_length=1)] | None = None
    overload: Annotated[list[OperationDefinitionOverload], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'OperationDefinition':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class OperationOutcomeIssue(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    severity: Literal['error', 'fatal', 'information', 'success', 'warning']
    code: Literal['business-rule', 'code-invalid', 'conflict', 'deleted', 'duplicate', 'exception', 'expired', 'extension', 'forbidden', 'incomplete', 'informational', 'invalid', 'invariant', 'limited-filter', 'lock-error', 'login', 'multiple-matches', 'no-store', 'not-found', 'not-supported', 'processing', 'required', 'security', 'structure', 'success', 'suppressed', 'throttled', 'timeout', 'too-costly', 'too-long', 'transient', 'unknown', 'value']
    details: fhir_types.CodeableConcept | None = None
    diagnostics: FHIRString | None = None
    location: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    expression: Annotated[list[FHIRString], Field(min_length=1)] | None = None
class OperationOutcome(DomainResourceModel):
    resourceType: Literal['OperationOutcome']
    issue: Annotated[list[OperationOutcomeIssue], Field(min_length=1)]

class OrganizationQualification(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    period: fhir_types.Period | None = None
    issuer: fhir_types.Reference | None = None
class Organization(DomainResourceModel):
    resourceType: Literal['Organization']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    alias: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    contact: Annotated[list[fhir_types.ExtendedContactDetail], Field(min_length=1)] | None = None
    partOf: fhir_types.Reference | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    qualification: Annotated[list[OrganizationQualification], Field(min_length=1)] | None = None

class OrganizationAffiliation(DomainResourceModel):
    resourceType: Literal['OrganizationAffiliation']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    period: fhir_types.Period | None = None
    organization: fhir_types.Reference | None = None
    participatingOrganization: fhir_types.Reference | None = None
    network: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    code: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    specialty: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    location: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    healthcareService: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    contact: Annotated[list[fhir_types.ExtendedContactDetail], Field(min_length=1)] | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class PackagedProductDefinitionLegalStatusOfSupply(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    jurisdiction: fhir_types.CodeableConcept | None = None
class PackagedProductDefinitionPackagingProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueDate: FHIRDate | None = None
    valueBoolean: StrictBool | None = None
    valueAttachment: fhir_types.Attachment | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'PackagedProductDefinitionPackagingProperty':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueQuantity', 'valueDate', 'valueBoolean', 'valueAttachment',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class PackagedProductDefinitionPackagingContainedItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    item: fhir_types.CodeableReference
    amount: fhir_types.Quantity | None = None
class PackagedProductDefinitionPackaging(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    componentPart: StrictBool | None = None
    quantity: FHIRInteger | None = None
    material: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    alternateMaterial: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    shelfLifeStorage: Annotated[list[fhir_types.ProductShelfLife], Field(min_length=1)] | None = None
    manufacturer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    property: Annotated[list[PackagedProductDefinitionPackagingProperty], Field(min_length=1)] | None = None
    containedItem: Annotated[list[PackagedProductDefinitionPackagingContainedItem], Field(min_length=1)] | None = None
    packaging: Annotated[list[PackagedProductDefinitionPackaging], Field(min_length=1)] | None = None
class PackagedProductDefinition(DomainResourceModel):
    resourceType: Literal['PackagedProductDefinition']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    type: fhir_types.CodeableConcept | None = None
    packageFor: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: fhir_types.CodeableConcept | None = None
    statusDate: FHIRDateTime | None = None
    containedItemQuantity: Annotated[list[fhir_types.Quantity], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    legalStatusOfSupply: Annotated[list[PackagedProductDefinitionLegalStatusOfSupply], Field(min_length=1)] | None = None
    marketingStatus: Annotated[list[fhir_types.MarketingStatus], Field(min_length=1)] | None = None
    copackagedIndicator: StrictBool | None = None
    manufacturer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    attachedDocument: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    packaging: PackagedProductDefinitionPackaging | None = None
    characteristic: Annotated[list[PackagedProductDefinitionPackagingProperty], Field(min_length=1)] | None = None

class ParametersParameter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    valueBase64Binary: StrictStr | None = None
    valueBoolean: StrictBool | None = None
    valueCanonical: StrictStr | None = None
    valueCode: FHIRCode | None = None
    valueDate: FHIRDate | None = None
    valueDateTime: FHIRDateTime | None = None
    valueDecimal: FHIRDecimal | None = None
    valueId: FHIRId | None = None
    valueInstant: FHIRInstant | None = None
    valueInteger: FHIRInteger | None = None
    valueInteger64: FHIRInteger64 | None = None
    valueMarkdown: StrictStr | None = None
    valueOid: StrictStr | None = None
    valuePositiveInt: FHIRPositiveInt | None = None
    valueString: FHIRString | None = None
    valueTime: FHIRTime | None = None
    valueUnsignedInt: FHIRUnsignedInt | None = None
    valueUri: StrictStr | None = None
    valueUrl: StrictStr | None = None
    valueUuid: StrictStr | None = None
    valueAddress: fhir_types.Address | None = None
    valueAge: fhir_types.Age | None = None
    valueAnnotation: fhir_types.Annotation | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueCodeableReference: fhir_types.CodeableReference | None = None
    valueCoding: fhir_types.Coding | None = None
    valueContactPoint: fhir_types.ContactPoint | None = None
    valueCount: fhir_types.Count | None = None
    valueDistance: fhir_types.Distance | None = None
    valueDuration: fhir_types.Duration | None = None
    valueHumanName: fhir_types.HumanName | None = None
    valueIdentifier: fhir_types.Identifier | None = None
    valueMoney: fhir_types.Money | None = None
    valuePeriod: fhir_types.Period | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    valueRatio: fhir_types.Ratio | None = None
    valueRatioRange: fhir_types.RatioRange | None = None
    valueReference: fhir_types.Reference | None = None
    valueSampledData: fhir_types.SampledData | None = None
    valueSignature: fhir_types.Signature | None = None
    valueTiming: fhir_types.Timing | None = None
    valueContactDetail: fhir_types.ContactDetail | None = None
    valueDataRequirement: fhir_types.DataRequirement | None = None
    valueExpression: fhir_types.Expression | None = None
    valueParameterDefinition: fhir_types.ParameterDefinition | None = None
    valueRelatedArtifact: fhir_types.RelatedArtifact | None = None
    valueTriggerDefinition: fhir_types.TriggerDefinition | None = None
    valueUsageContext: fhir_types.UsageContext | None = None
    valueAvailability: fhir_types.Availability | None = None
    valueExtendedContactDetail: fhir_types.ExtendedContactDetail | None = None
    valueDosage: fhir_types.Dosage | None = None
    valueMeta: fhir_types.Meta | None = None
    resource: dict[str, Any] | None = None
    part: Annotated[list[ParametersParameter], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ParametersParameter':
        _present = sum(1 for _f in ('valueBase64Binary', 'valueBoolean', 'valueCanonical', 'valueCode', 'valueDate', 'valueDateTime', 'valueDecimal', 'valueId', 'valueInstant', 'valueInteger', 'valueInteger64', 'valueMarkdown', 'valueOid', 'valuePositiveInt', 'valueString', 'valueTime', 'valueUnsignedInt', 'valueUri', 'valueUrl', 'valueUuid', 'valueAddress', 'valueAge', 'valueAnnotation', 'valueAttachment', 'valueCodeableConcept', 'valueCodeableReference', 'valueCoding', 'valueContactPoint', 'valueCount', 'valueDistance', 'valueDuration', 'valueHumanName', 'valueIdentifier', 'valueMoney', 'valuePeriod', 'valueQuantity', 'valueRange', 'valueRatio', 'valueRatioRange', 'valueReference', 'valueSampledData', 'valueSignature', 'valueTiming', 'valueContactDetail', 'valueDataRequirement', 'valueExpression', 'valueParameterDefinition', 'valueRelatedArtifact', 'valueTriggerDefinition', 'valueUsageContext', 'valueAvailability', 'valueExtendedContactDetail', 'valueDosage', 'valueMeta',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class Parameters(DomainResourceModel):
    resourceType: Literal['Parameters']
    parameter: Annotated[list[ParametersParameter], Field(min_length=1)] | None = None

class PatientContact(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    relationship: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    name: fhir_types.HumanName | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    address: fhir_types.Address | None = None
    gender: Literal['female', 'male', 'other', 'unknown'] | None = None
    organization: fhir_types.Reference | None = None
    period: fhir_types.Period | None = None
class PatientCommunication(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    language: fhir_types.CodeableConcept
    preferred: StrictBool | None = None
class PatientLink(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    other: fhir_types.Reference
    type: Literal['refer', 'replaced-by', 'replaces', 'seealso']
class Patient(DomainResourceModel):
    resourceType: Literal['Patient']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    name: Annotated[list[fhir_types.HumanName], Field(min_length=1)] | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    gender: Literal['female', 'male', 'other', 'unknown'] | None = None
    birthDate: FHIRDate | None = None
    deceasedBoolean: StrictBool | None = None
    deceasedDateTime: FHIRDateTime | None = None
    address: Annotated[list[fhir_types.Address], Field(min_length=1)] | None = None
    maritalStatus: fhir_types.CodeableConcept | None = None
    multipleBirthBoolean: StrictBool | None = None
    multipleBirthInteger: FHIRInteger | None = None
    photo: Annotated[list[fhir_types.Attachment], Field(min_length=1)] | None = None
    contact: Annotated[list[PatientContact], Field(min_length=1)] | None = None
    communication: Annotated[list[PatientCommunication], Field(min_length=1)] | None = None
    generalPractitioner: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    managingOrganization: fhir_types.Reference | None = None
    link: Annotated[list[PatientLink], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Patient':
        _present = sum(1 for _f in ('deceasedBoolean', 'deceasedDateTime',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('deceased[x] allows at most one value')
        _present = sum(1 for _f in ('multipleBirthBoolean', 'multipleBirthInteger',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('multipleBirth[x] allows at most one value')
        return self

class PaymentNotice(DomainResourceModel):
    resourceType: Literal['PaymentNotice']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    request: fhir_types.Reference | None = None
    response: fhir_types.Reference | None = None
    created: FHIRDateTime
    reporter: fhir_types.Reference | None = None
    payment: fhir_types.Reference | None = None
    paymentDate: FHIRDate | None = None
    payee: fhir_types.Reference | None = None
    recipient: fhir_types.Reference
    amount: fhir_types.Money
    paymentStatus: fhir_types.CodeableConcept | None = None

class PaymentReconciliationAllocation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: fhir_types.Identifier | None = None
    predecessor: fhir_types.Identifier | None = None
    target: fhir_types.Reference | None = None
    targetItemString: FHIRString | None = None
    targetItemIdentifier: fhir_types.Identifier | None = None
    targetItemPositiveInt: FHIRPositiveInt | None = None
    encounter: fhir_types.Reference | None = None
    account: fhir_types.Reference | None = None
    type: fhir_types.CodeableConcept | None = None
    submitter: fhir_types.Reference | None = None
    response: fhir_types.Reference | None = None
    date: FHIRDate | None = None
    responsible: fhir_types.Reference | None = None
    payee: fhir_types.Reference | None = None
    amount: fhir_types.Money | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'PaymentReconciliationAllocation':
        _present = sum(1 for _f in ('targetItemString', 'targetItemIdentifier', 'targetItemPositiveInt',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('targetItem[x] allows at most one value')
        return self
class PaymentReconciliationProcessNote(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['display', 'print', 'printoper'] | None = None
    text: FHIRString | None = None
class PaymentReconciliation(DomainResourceModel):
    resourceType: Literal['PaymentReconciliation']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    kind: fhir_types.CodeableConcept | None = None
    period: fhir_types.Period | None = None
    created: FHIRDateTime
    enterer: fhir_types.Reference | None = None
    issuerType: fhir_types.CodeableConcept | None = None
    paymentIssuer: fhir_types.Reference | None = None
    request: fhir_types.Reference | None = None
    requestor: fhir_types.Reference | None = None
    outcome: Literal['complete', 'error', 'partial', 'queued'] | None = None
    disposition: FHIRString | None = None
    date: FHIRDate
    location: fhir_types.Reference | None = None
    method: fhir_types.CodeableConcept | None = None
    cardBrand: FHIRString | None = None
    accountNumber: FHIRString | None = None
    expirationDate: FHIRDate | None = None
    processor: FHIRString | None = None
    referenceNumber: FHIRString | None = None
    authorization: FHIRString | None = None
    tenderedAmount: fhir_types.Money | None = None
    returnedAmount: fhir_types.Money | None = None
    amount: fhir_types.Money
    paymentIdentifier: fhir_types.Identifier | None = None
    allocation: Annotated[list[PaymentReconciliationAllocation], Field(min_length=1)] | None = None
    formCode: fhir_types.CodeableConcept | None = None
    processNote: Annotated[list[PaymentReconciliationProcessNote], Field(min_length=1)] | None = None

class PermissionJustification(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    basis: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    evidence: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class PermissionRuleDataResource(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    meaning: Literal['authoredby', 'dependents', 'instance', 'related']
    reference: fhir_types.Reference
class PermissionRuleData(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    resource: Annotated[list[PermissionRuleDataResource], Field(min_length=1)] | None = None
    security: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    period: Annotated[list[fhir_types.Period], Field(min_length=1)] | None = None
    expression: fhir_types.Expression | None = None
class PermissionRuleActivity(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    actor: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    action: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class PermissionRule(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['deny', 'permit'] | None = None
    data: Annotated[list[PermissionRuleData], Field(min_length=1)] | None = None
    activity: Annotated[list[PermissionRuleActivity], Field(min_length=1)] | None = None
    limit: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class Permission(DomainResourceModel):
    resourceType: Literal['Permission']
    status: Literal['active', 'draft', 'entered-in-error', 'rejected']
    asserter: fhir_types.Reference | None = None
    date: Annotated[list[FHIRDateTime], Field(min_length=1)] | None = None
    validity: fhir_types.Period | None = None
    justification: PermissionJustification | None = None
    combining: Literal['deny-overrides', 'deny-unless-permit', 'ordered-deny-overrides', 'ordered-permit-overrides', 'permit-overrides', 'permit-unless-deny']
    rule: Annotated[list[PermissionRule], Field(min_length=1)] | None = None

class PersonCommunication(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    language: fhir_types.CodeableConcept
    preferred: StrictBool | None = None
class PersonLink(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    target: fhir_types.Reference
    assurance: Literal['level1', 'level2', 'level3', 'level4'] | None = None
class Person(DomainResourceModel):
    resourceType: Literal['Person']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    name: Annotated[list[fhir_types.HumanName], Field(min_length=1)] | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    gender: Literal['female', 'male', 'other', 'unknown'] | None = None
    birthDate: FHIRDate | None = None
    deceasedBoolean: StrictBool | None = None
    deceasedDateTime: FHIRDateTime | None = None
    address: Annotated[list[fhir_types.Address], Field(min_length=1)] | None = None
    maritalStatus: fhir_types.CodeableConcept | None = None
    photo: Annotated[list[fhir_types.Attachment], Field(min_length=1)] | None = None
    communication: Annotated[list[PersonCommunication], Field(min_length=1)] | None = None
    managingOrganization: fhir_types.Reference | None = None
    link: Annotated[list[PersonLink], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Person':
        _present = sum(1 for _f in ('deceasedBoolean', 'deceasedDateTime',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('deceased[x] allows at most one value')
        return self

class PlanDefinitionGoalTarget(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    measure: fhir_types.CodeableConcept | None = None
    detailQuantity: fhir_types.Quantity | None = None
    detailRange: fhir_types.Range | None = None
    detailCodeableConcept: fhir_types.CodeableConcept | None = None
    detailString: FHIRString | None = None
    detailBoolean: StrictBool | None = None
    detailInteger: FHIRInteger | None = None
    detailRatio: fhir_types.Ratio | None = None
    due: fhir_types.Duration | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'PlanDefinitionGoalTarget':
        _present = sum(1 for _f in ('detailQuantity', 'detailRange', 'detailCodeableConcept', 'detailString', 'detailBoolean', 'detailInteger', 'detailRatio',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('detail[x] allows at most one value')
        return self
class PlanDefinitionGoal(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept | None = None
    description: fhir_types.CodeableConcept
    priority: fhir_types.CodeableConcept | None = None
    start: fhir_types.CodeableConcept | None = None
    addresses: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    documentation: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    target: Annotated[list[PlanDefinitionGoalTarget], Field(min_length=1)] | None = None
class PlanDefinitionActorOption(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['careteam', 'device', 'group', 'healthcareservice', 'location', 'organization', 'patient', 'practitioner', 'practitionerrole', 'relatedperson'] | None = None
    typeCanonical: StrictStr | None = None
    typeReference: fhir_types.Reference | None = None
    role: fhir_types.CodeableConcept | None = None
class PlanDefinitionActor(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    title: FHIRString | None = None
    description: StrictStr | None = None
    option: Annotated[list[PlanDefinitionActorOption], Field(min_length=1)]
class PlanDefinitionActionCondition(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    kind: Literal['applicability', 'start', 'stop']
    expression: fhir_types.Expression | None = None
class PlanDefinitionActionInput(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    title: FHIRString | None = None
    requirement: fhir_types.DataRequirement | None = None
    relatedData: FHIRId | None = None
class PlanDefinitionActionOutput(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    title: FHIRString | None = None
    requirement: fhir_types.DataRequirement | None = None
    relatedData: FHIRString | None = None
class PlanDefinitionActionRelatedAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    targetId: FHIRId
    relationship: Literal['after', 'after-end', 'after-start', 'before', 'before-end', 'before-start', 'concurrent', 'concurrent-with-end', 'concurrent-with-start']
    endRelationship: Literal['after', 'after-end', 'after-start', 'before', 'before-end', 'before-start', 'concurrent', 'concurrent-with-end', 'concurrent-with-start'] | None = None
    offsetDuration: fhir_types.Duration | None = None
    offsetRange: fhir_types.Range | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'PlanDefinitionActionRelatedAction':
        _present = sum(1 for _f in ('offsetDuration', 'offsetRange',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('offset[x] allows at most one value')
        return self
class PlanDefinitionActionParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    actorId: FHIRString | None = None
    type: Literal['careteam', 'device', 'group', 'healthcareservice', 'location', 'organization', 'patient', 'practitioner', 'practitionerrole', 'relatedperson'] | None = None
    typeCanonical: StrictStr | None = None
    typeReference: fhir_types.Reference | None = None
    role: fhir_types.CodeableConcept | None = None
    function: fhir_types.CodeableConcept | None = None
class PlanDefinitionActionDynamicValue(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    path: FHIRString | None = None
    expression: fhir_types.Expression | None = None
class PlanDefinitionAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRString | None = None
    prefix: FHIRString | None = None
    title: FHIRString | None = None
    description: StrictStr | None = None
    textEquivalent: StrictStr | None = None
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    code: fhir_types.CodeableConcept | None = None
    reason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    documentation: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    goalId: Annotated[list[FHIRId], Field(min_length=1)] | None = None
    subjectCodeableConcept: fhir_types.CodeableConcept | None = None
    subjectReference: fhir_types.Reference | None = None
    subjectCanonical: StrictStr | None = None
    trigger: Annotated[list[fhir_types.TriggerDefinition], Field(min_length=1)] | None = None
    condition: Annotated[list[PlanDefinitionActionCondition], Field(min_length=1)] | None = None
    input: Annotated[list[PlanDefinitionActionInput], Field(min_length=1)] | None = None
    output: Annotated[list[PlanDefinitionActionOutput], Field(min_length=1)] | None = None
    relatedAction: Annotated[list[PlanDefinitionActionRelatedAction], Field(min_length=1)] | None = None
    timingAge: fhir_types.Age | None = None
    timingDuration: fhir_types.Duration | None = None
    timingRange: fhir_types.Range | None = None
    timingTiming: fhir_types.Timing | None = None
    location: fhir_types.CodeableReference | None = None
    participant: Annotated[list[PlanDefinitionActionParticipant], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    groupingBehavior: Literal['logical-group', 'sentence-group', 'visual-group'] | None = None
    selectionBehavior: Literal['all', 'all-or-none', 'any', 'at-most-one', 'exactly-one', 'one-or-more'] | None = None
    requiredBehavior: Literal['could', 'must', 'must-unless-documented'] | None = None
    precheckBehavior: Literal['no', 'yes'] | None = None
    cardinalityBehavior: Literal['multiple', 'single'] | None = None
    definitionCanonical: StrictStr | None = None
    definitionUri: StrictStr | None = None
    transform: StrictStr | None = None
    dynamicValue: Annotated[list[PlanDefinitionActionDynamicValue], Field(min_length=1)] | None = None
    action: Annotated[list[PlanDefinitionAction], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'PlanDefinitionAction':
        _present = sum(1 for _f in ('subjectCodeableConcept', 'subjectReference', 'subjectCanonical',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('subject[x] allows at most one value')
        _present = sum(1 for _f in ('timingAge', 'timingDuration', 'timingRange', 'timingTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('timing[x] allows at most one value')
        _present = sum(1 for _f in ('definitionCanonical', 'definitionUri',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('definition[x] allows at most one value')
        return self
class PlanDefinition(DomainResourceModel):
    resourceType: Literal['PlanDefinition']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    subtitle: FHIRString | None = None
    type: fhir_types.CodeableConcept | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    subjectCodeableConcept: fhir_types.CodeableConcept | None = None
    subjectReference: fhir_types.Reference | None = None
    subjectCanonical: StrictStr | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    usage: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    topic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    library: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    goal: Annotated[list[PlanDefinitionGoal], Field(min_length=1)] | None = None
    actor: Annotated[list[PlanDefinitionActor], Field(min_length=1)] | None = None
    action: Annotated[list[PlanDefinitionAction], Field(min_length=1)] | None = None
    asNeededBoolean: StrictBool | None = None
    asNeededCodeableConcept: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'PlanDefinition':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        _present = sum(1 for _f in ('subjectCodeableConcept', 'subjectReference', 'subjectCanonical',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('subject[x] allows at most one value')
        _present = sum(1 for _f in ('asNeededBoolean', 'asNeededCodeableConcept',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('asNeeded[x] allows at most one value')
        return self

class PractitionerQualification(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    period: fhir_types.Period | None = None
    issuer: fhir_types.Reference | None = None
class PractitionerCommunication(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    language: fhir_types.CodeableConcept
    preferred: StrictBool | None = None
class Practitioner(DomainResourceModel):
    resourceType: Literal['Practitioner']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    name: Annotated[list[fhir_types.HumanName], Field(min_length=1)] | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    gender: Literal['female', 'male', 'other', 'unknown'] | None = None
    birthDate: FHIRDate | None = None
    deceasedBoolean: StrictBool | None = None
    deceasedDateTime: FHIRDateTime | None = None
    address: Annotated[list[fhir_types.Address], Field(min_length=1)] | None = None
    photo: Annotated[list[fhir_types.Attachment], Field(min_length=1)] | None = None
    qualification: Annotated[list[PractitionerQualification], Field(min_length=1)] | None = None
    communication: Annotated[list[PractitionerCommunication], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Practitioner':
        _present = sum(1 for _f in ('deceasedBoolean', 'deceasedDateTime',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('deceased[x] allows at most one value')
        return self

class PractitionerRole(DomainResourceModel):
    resourceType: Literal['PractitionerRole']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    period: fhir_types.Period | None = None
    practitioner: fhir_types.Reference | None = None
    organization: fhir_types.Reference | None = None
    code: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    specialty: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    location: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    healthcareService: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    contact: Annotated[list[fhir_types.ExtendedContactDetail], Field(min_length=1)] | None = None
    characteristic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    communication: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    availability: Annotated[list[fhir_types.Availability], Field(min_length=1)] | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class ProcedurePerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
    onBehalfOf: fhir_types.Reference | None = None
    period: fhir_types.Period | None = None
class ProcedureFocalDevice(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    action: fhir_types.CodeableConcept | None = None
    manipulated: fhir_types.Reference
class Procedure(DomainResourceModel):
    resourceType: Literal['Procedure']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiatesUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['completed', 'entered-in-error', 'in-progress', 'not-done', 'on-hold', 'preparation', 'stopped', 'unknown']
    statusReason: fhir_types.CodeableConcept | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    subject: fhir_types.Reference
    focus: fhir_types.Reference | None = None
    encounter: fhir_types.Reference | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrencePeriod: fhir_types.Period | None = None
    occurrenceString: FHIRString | None = None
    occurrenceAge: fhir_types.Age | None = None
    occurrenceRange: fhir_types.Range | None = None
    occurrenceTiming: fhir_types.Timing | None = None
    recorded: FHIRDateTime | None = None
    recorder: fhir_types.Reference | None = None
    reportedBoolean: StrictBool | None = None
    reportedReference: fhir_types.Reference | None = None
    performer: Annotated[list[ProcedurePerformer], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    bodySite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    outcome: fhir_types.CodeableConcept | None = None
    report: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    complication: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    followUp: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    focalDevice: Annotated[list[ProcedureFocalDevice], Field(min_length=1)] | None = None
    used: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Procedure':
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrencePeriod', 'occurrenceString', 'occurrenceAge', 'occurrenceRange', 'occurrenceTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurrence[x] allows at most one value')
        _present = sum(1 for _f in ('reportedBoolean', 'reportedReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('reported[x] allows at most one value')
        return self

class ProvenanceAgent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    role: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    who: fhir_types.Reference
    onBehalfOf: fhir_types.Reference | None = None
class ProvenanceEntity(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    role: Literal['instantiates', 'quotation', 'removal', 'revision', 'source']
    what: fhir_types.Reference
    agent: Annotated[list[ProvenanceAgent], Field(min_length=1)] | None = None
class Provenance(DomainResourceModel):
    resourceType: Literal['Provenance']
    target: Annotated[list[fhir_types.Reference], Field(min_length=1)]
    occurredPeriod: fhir_types.Period | None = None
    occurredDateTime: FHIRDateTime | None = None
    recorded: FHIRInstant | None = None
    policy: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    authorization: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    activity: fhir_types.CodeableConcept | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    patient: fhir_types.Reference | None = None
    encounter: fhir_types.Reference | None = None
    agent: Annotated[list[ProvenanceAgent], Field(min_length=1)]
    entity: Annotated[list[ProvenanceEntity], Field(min_length=1)] | None = None
    signature: Annotated[list[fhir_types.Signature], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Provenance':
        _present = sum(1 for _f in ('occurredPeriod', 'occurredDateTime',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurred[x] allows at most one value')
        return self

class QuestionnaireItemEnableWhen(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    question: FHIRString
    operator: Literal['!=', '<', '<=', '=', '>', '>=', 'exists']
    answerBoolean: StrictBool | None = None
    answerDecimal: FHIRDecimal | None = None
    answerInteger: FHIRInteger | None = None
    answerDate: FHIRDate | None = None
    answerDateTime: FHIRDateTime | None = None
    answerTime: FHIRTime | None = None
    answerString: FHIRString | None = None
    answerCoding: fhir_types.Coding | None = None
    answerQuantity: fhir_types.Quantity | None = None
    answerReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'QuestionnaireItemEnableWhen':
        _present = sum(1 for _f in ('answerBoolean', 'answerDecimal', 'answerInteger', 'answerDate', 'answerDateTime', 'answerTime', 'answerString', 'answerCoding', 'answerQuantity', 'answerReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('answer[x] requires exactly one value')
        return self
class QuestionnaireItemAnswerOption(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    valueInteger: FHIRInteger | None = None
    valueDate: FHIRDate | None = None
    valueTime: FHIRTime | None = None
    valueString: FHIRString | None = None
    valueCoding: fhir_types.Coding | None = None
    valueReference: fhir_types.Reference | None = None
    initialSelected: StrictBool | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'QuestionnaireItemAnswerOption':
        _present = sum(1 for _f in ('valueInteger', 'valueDate', 'valueTime', 'valueString', 'valueCoding', 'valueReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class QuestionnaireItemInitial(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    valueBoolean: StrictBool | None = None
    valueDecimal: FHIRDecimal | None = None
    valueInteger: FHIRInteger | None = None
    valueDate: FHIRDate | None = None
    valueDateTime: FHIRDateTime | None = None
    valueTime: FHIRTime | None = None
    valueString: FHIRString | None = None
    valueUri: StrictStr | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueCoding: fhir_types.Coding | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'QuestionnaireItemInitial':
        _present = sum(1 for _f in ('valueBoolean', 'valueDecimal', 'valueInteger', 'valueDate', 'valueDateTime', 'valueTime', 'valueString', 'valueUri', 'valueAttachment', 'valueCoding', 'valueQuantity', 'valueReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class QuestionnaireItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRString
    definition: StrictStr | None = None
    code: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    prefix: FHIRString | None = None
    text: FHIRString | None = None
    type: Literal['attachment', 'boolean', 'coding', 'date', 'dateTime', 'decimal', 'display', 'group', 'integer', 'quantity', 'question', 'reference', 'string', 'text', 'time', 'url']
    enableWhen: Annotated[list[QuestionnaireItemEnableWhen], Field(min_length=1)] | None = None
    enableBehavior: Literal['all', 'any'] | None = None
    disabledDisplay: Literal['hidden', 'protected'] | None = None
    required: StrictBool | None = None
    repeats: StrictBool | None = None
    readOnly: StrictBool | None = None
    maxLength: FHIRInteger | None = None
    answerConstraint: Literal['optionsOnly', 'optionsOrString', 'optionsOrType'] | None = None
    answerValueSet: StrictStr | None = None
    answerOption: Annotated[list[QuestionnaireItemAnswerOption], Field(min_length=1)] | None = None
    initial: Annotated[list[QuestionnaireItemInitial], Field(min_length=1)] | None = None
    item: Annotated[list[QuestionnaireItem], Field(min_length=1)] | None = None
class Questionnaire(DomainResourceModel):
    resourceType: Literal['Questionnaire']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    derivedFrom: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    subjectType: Annotated[list[FHIRCode], Field(min_length=1)] | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    code: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    item: Annotated[list[QuestionnaireItem], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Questionnaire':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class QuestionnaireResponseItemAnswer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    valueBoolean: StrictBool | None = None
    valueDecimal: FHIRDecimal | None = None
    valueInteger: FHIRInteger | None = None
    valueDate: FHIRDate | None = None
    valueDateTime: FHIRDateTime | None = None
    valueTime: FHIRTime | None = None
    valueString: FHIRString | None = None
    valueUri: StrictStr | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueCoding: fhir_types.Coding | None = None
    valueQuantity: fhir_types.SimpleQuantity | None = None
    valueReference: fhir_types.Reference | None = None
    item: Annotated[list[QuestionnaireResponseItem], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'QuestionnaireResponseItemAnswer':
        _present = sum(1 for _f in ('valueBoolean', 'valueDecimal', 'valueInteger', 'valueDate', 'valueDateTime', 'valueTime', 'valueString', 'valueUri', 'valueAttachment', 'valueCoding', 'valueQuantity', 'valueReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class QuestionnaireResponseItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRString
    definition: StrictStr | None = None
    text: FHIRString | None = None
    answer: Annotated[list[QuestionnaireResponseItemAnswer], Field(min_length=1)] | None = None
    item: Annotated[list[QuestionnaireResponseItem], Field(min_length=1)] | None = None
class QuestionnaireResponse(DomainResourceModel):
    resourceType: Literal['QuestionnaireResponse']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    questionnaire: StrictStr
    status: Literal['amended', 'completed', 'entered-in-error', 'in-progress', 'stopped']
    subject: fhir_types.Reference | None = None
    encounter: fhir_types.Reference | None = None
    authored: FHIRDateTime | None = None
    author: fhir_types.Reference | None = None
    source: fhir_types.Reference | None = None
    item: Annotated[list[QuestionnaireResponseItem], Field(min_length=1)] | None = None

class RegulatedAuthorizationCase(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: fhir_types.Identifier | None = None
    type: fhir_types.CodeableConcept | None = None
    status: fhir_types.CodeableConcept | None = None
    datePeriod: fhir_types.Period | None = None
    dateDateTime: FHIRDateTime | None = None
    application: Annotated[list[RegulatedAuthorizationCase], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'RegulatedAuthorizationCase':
        _present = sum(1 for _f in ('datePeriod', 'dateDateTime',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('date[x] allows at most one value')
        return self
class RegulatedAuthorization(DomainResourceModel):
    resourceType: Literal['RegulatedAuthorization']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    subject: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    description: StrictStr | None = None
    region: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    status: fhir_types.CodeableConcept | None = None
    statusDate: FHIRDateTime | None = None
    validityPeriod: fhir_types.Period | None = None
    indication: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    intendedUse: fhir_types.CodeableConcept | None = None
    basis: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    holder: fhir_types.Reference | None = None
    regulator: fhir_types.Reference | None = None
    attachedDocument: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    case: RegulatedAuthorizationCase | None = None

class RelatedPersonCommunication(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    language: fhir_types.CodeableConcept
    preferred: StrictBool | None = None
class RelatedPerson(DomainResourceModel):
    resourceType: Literal['RelatedPerson']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    patient: fhir_types.Reference
    relationship: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    name: Annotated[list[fhir_types.HumanName], Field(min_length=1)] | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    gender: Literal['female', 'male', 'other', 'unknown'] | None = None
    birthDate: FHIRDate | None = None
    address: Annotated[list[fhir_types.Address], Field(min_length=1)] | None = None
    photo: Annotated[list[fhir_types.Attachment], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
    communication: Annotated[list[RelatedPersonCommunication], Field(min_length=1)] | None = None

class RequestOrchestrationActionCondition(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    kind: Literal['applicability', 'start', 'stop']
    expression: fhir_types.Expression | None = None
class RequestOrchestrationActionInput(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    title: FHIRString | None = None
    requirement: fhir_types.DataRequirement | None = None
    relatedData: FHIRId | None = None
class RequestOrchestrationActionOutput(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    title: FHIRString | None = None
    requirement: fhir_types.DataRequirement | None = None
    relatedData: FHIRString | None = None
class RequestOrchestrationActionRelatedAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    targetId: FHIRId
    relationship: Literal['after', 'after-end', 'after-start', 'before', 'before-end', 'before-start', 'concurrent', 'concurrent-with-end', 'concurrent-with-start']
    endRelationship: Literal['after', 'after-end', 'after-start', 'before', 'before-end', 'before-start', 'concurrent', 'concurrent-with-end', 'concurrent-with-start'] | None = None
    offsetDuration: fhir_types.Duration | None = None
    offsetRange: fhir_types.Range | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'RequestOrchestrationActionRelatedAction':
        _present = sum(1 for _f in ('offsetDuration', 'offsetRange',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('offset[x] allows at most one value')
        return self
class RequestOrchestrationActionParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['careteam', 'device', 'group', 'healthcareservice', 'location', 'organization', 'patient', 'practitioner', 'practitionerrole', 'relatedperson'] | None = None
    typeCanonical: StrictStr | None = None
    typeReference: fhir_types.Reference | None = None
    role: fhir_types.CodeableConcept | None = None
    function: fhir_types.CodeableConcept | None = None
    actorCanonical: StrictStr | None = None
    actorReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'RequestOrchestrationActionParticipant':
        _present = sum(1 for _f in ('actorCanonical', 'actorReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('actor[x] allows at most one value')
        return self
class RequestOrchestrationActionDynamicValue(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    path: FHIRString | None = None
    expression: fhir_types.Expression | None = None
class RequestOrchestrationAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRString | None = None
    prefix: FHIRString | None = None
    title: FHIRString | None = None
    description: StrictStr | None = None
    textEquivalent: StrictStr | None = None
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    code: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    documentation: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    goal: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    condition: Annotated[list[RequestOrchestrationActionCondition], Field(min_length=1)] | None = None
    input: Annotated[list[RequestOrchestrationActionInput], Field(min_length=1)] | None = None
    output: Annotated[list[RequestOrchestrationActionOutput], Field(min_length=1)] | None = None
    relatedAction: Annotated[list[RequestOrchestrationActionRelatedAction], Field(min_length=1)] | None = None
    timingDateTime: FHIRDateTime | None = None
    timingAge: fhir_types.Age | None = None
    timingPeriod: fhir_types.Period | None = None
    timingDuration: fhir_types.Duration | None = None
    timingRange: fhir_types.Range | None = None
    timingTiming: fhir_types.Timing | None = None
    location: fhir_types.CodeableReference | None = None
    participant: Annotated[list[RequestOrchestrationActionParticipant], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    groupingBehavior: Literal['logical-group', 'sentence-group', 'visual-group'] | None = None
    selectionBehavior: Literal['all', 'all-or-none', 'any', 'at-most-one', 'exactly-one', 'one-or-more'] | None = None
    requiredBehavior: Literal['could', 'must', 'must-unless-documented'] | None = None
    precheckBehavior: Literal['no', 'yes'] | None = None
    cardinalityBehavior: Literal['multiple', 'single'] | None = None
    resource: fhir_types.Reference | None = None
    definitionCanonical: StrictStr | None = None
    definitionUri: StrictStr | None = None
    transform: StrictStr | None = None
    dynamicValue: Annotated[list[RequestOrchestrationActionDynamicValue], Field(min_length=1)] | None = None
    action: Annotated[list[RequestOrchestrationAction], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'RequestOrchestrationAction':
        _present = sum(1 for _f in ('timingDateTime', 'timingAge', 'timingPeriod', 'timingDuration', 'timingRange', 'timingTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('timing[x] allows at most one value')
        _present = sum(1 for _f in ('definitionCanonical', 'definitionUri',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('definition[x] allows at most one value')
        return self
class RequestOrchestration(DomainResourceModel):
    resourceType: Literal['RequestOrchestration']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiatesUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    replaces: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    groupIdentifier: fhir_types.Identifier | None = None
    status: Literal['active', 'completed', 'draft', 'entered-in-error', 'on-hold', 'revoked', 'unknown']
    intent: Literal['directive', 'filler-order', 'instance-order', 'option', 'order', 'original-order', 'plan', 'proposal', 'reflex-order']
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    code: fhir_types.CodeableConcept | None = None
    subject: fhir_types.Reference | None = None
    encounter: fhir_types.Reference | None = None
    authoredOn: FHIRDateTime | None = None
    author: fhir_types.Reference | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    goal: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    action: Annotated[list[RequestOrchestrationAction], Field(min_length=1)] | None = None

class RequirementsStatement(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    key: FHIRId
    label: FHIRString | None = None
    conformance: Annotated[list[Literal['MAY', 'SHALL', 'SHOULD', 'SHOULD-NOT']], Field(min_length=1)] | None = None
    conditionality: StrictBool | None = None
    requirement: StrictStr
    derivedFrom: FHIRString | None = None
    parent: FHIRString | None = None
    satisfiedBy: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    reference: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    source: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class Requirements(DomainResourceModel):
    resourceType: Literal['Requirements']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    derivedFrom: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    reference: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    actor: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    statement: Annotated[list[RequirementsStatement], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Requirements':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class ResearchStudyLabel(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    value: FHIRString | None = None
class ResearchStudyAssociatedParty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    role: fhir_types.CodeableConcept
    period: Annotated[list[fhir_types.Period], Field(min_length=1)] | None = None
    classifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    party: fhir_types.Reference | None = None
class ResearchStudyProgressStatus(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    state: fhir_types.CodeableConcept
    actual: StrictBool | None = None
    period: fhir_types.Period | None = None
class ResearchStudyRecruitment(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    targetNumber: FHIRUnsignedInt | None = None
    actualNumber: FHIRUnsignedInt | None = None
    eligibility: fhir_types.Reference | None = None
    actualGroup: fhir_types.Reference | None = None
class ResearchStudyComparisonGroup(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkId: FHIRId | None = None
    name: FHIRString
    type: fhir_types.CodeableConcept | None = None
    description: StrictStr | None = None
    intendedExposure: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    observedGroup: fhir_types.Reference | None = None
class ResearchStudyObjective(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    type: fhir_types.CodeableConcept | None = None
    description: StrictStr | None = None
class ResearchStudyOutcomeMeasure(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    reference: fhir_types.Reference | None = None
class ResearchStudy(DomainResourceModel):
    resourceType: Literal['ResearchStudy']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    label: Annotated[list[ResearchStudyLabel], Field(min_length=1)] | None = None
    protocol: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    date: FHIRDateTime | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    primaryPurposeType: fhir_types.CodeableConcept | None = None
    phase: fhir_types.CodeableConcept | None = None
    studyDesign: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    focus: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    condition: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    keyword: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    region: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    descriptionSummary: StrictStr | None = None
    description: StrictStr | None = None
    period: fhir_types.Period | None = None
    site: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    classifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    associatedParty: Annotated[list[ResearchStudyAssociatedParty], Field(min_length=1)] | None = None
    progressStatus: Annotated[list[ResearchStudyProgressStatus], Field(min_length=1)] | None = None
    whyStopped: fhir_types.CodeableConcept | None = None
    recruitment: ResearchStudyRecruitment | None = None
    comparisonGroup: Annotated[list[ResearchStudyComparisonGroup], Field(min_length=1)] | None = None
    objective: Annotated[list[ResearchStudyObjective], Field(min_length=1)] | None = None
    outcomeMeasure: Annotated[list[ResearchStudyOutcomeMeasure], Field(min_length=1)] | None = None
    result: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class ResearchSubjectProgress(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    subjectState: fhir_types.CodeableConcept | None = None
    milestone: fhir_types.CodeableConcept | None = None
    reason: fhir_types.CodeableConcept | None = None
    startDate: FHIRDateTime | None = None
    endDate: FHIRDateTime | None = None
class ResearchSubject(DomainResourceModel):
    resourceType: Literal['ResearchSubject']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    progress: Annotated[list[ResearchSubjectProgress], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
    study: fhir_types.Reference
    subject: fhir_types.Reference
    assignedComparisonGroup: FHIRId | None = None
    actualComparisonGroup: FHIRId | None = None
    consent: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class RiskAssessmentPrediction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    outcome: fhir_types.CodeableConcept | None = None
    probabilityDecimal: FHIRDecimal | None = None
    probabilityRange: fhir_types.Range | None = None
    qualitativeRisk: fhir_types.CodeableConcept | None = None
    relativeRisk: FHIRDecimal | None = None
    whenPeriod: fhir_types.Period | None = None
    whenRange: fhir_types.Range | None = None
    rationale: FHIRString | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'RiskAssessmentPrediction':
        _present = sum(1 for _f in ('probabilityDecimal', 'probabilityRange',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('probability[x] allows at most one value')
        _present = sum(1 for _f in ('whenPeriod', 'whenRange',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('when[x] allows at most one value')
        return self
class RiskAssessment(DomainResourceModel):
    resourceType: Literal['RiskAssessment']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: fhir_types.Reference | None = None
    parent: fhir_types.Reference | None = None
    status: Literal['amended', 'cancelled', 'corrected', 'entered-in-error', 'final', 'preliminary', 'registered', 'unknown']
    method: fhir_types.CodeableConcept | None = None
    code: fhir_types.CodeableConcept | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrencePeriod: fhir_types.Period | None = None
    condition: fhir_types.Reference | None = None
    performer: fhir_types.Reference | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    basis: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    prediction: Annotated[list[RiskAssessmentPrediction], Field(min_length=1)] | None = None
    mitigation: FHIRString | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'RiskAssessment':
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrencePeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurrence[x] allows at most one value')
        return self

class Schedule(DomainResourceModel):
    resourceType: Literal['Schedule']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    serviceCategory: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    serviceType: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    specialty: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    actor: Annotated[list[fhir_types.Reference], Field(min_length=1)]
    planningHorizon: fhir_types.Period | None = None
    comment: StrictStr | None = None

class SearchParameterComponent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    definition: StrictStr
    expression: FHIRString
class SearchParameter(DomainResourceModel):
    resourceType: Literal['SearchParameter']
    url: StrictStr
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString
    title: FHIRString | None = None
    derivedFrom: StrictStr | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    code: FHIRCode
    base: Annotated[list[FHIRCode], Field(min_length=1)]
    type: Literal['composite', 'date', 'number', 'quantity', 'reference', 'special', 'string', 'token', 'uri']
    expression: FHIRString | None = None
    processingMode: Literal['normal', 'other', 'phonetic'] | None = None
    constraint: FHIRString | None = None
    target: Annotated[list[FHIRCode], Field(min_length=1)] | None = None
    multipleOr: StrictBool | None = None
    multipleAnd: StrictBool | None = None
    comparator: Annotated[list[Literal['ap', 'eb', 'eq', 'ge', 'gt', 'le', 'lt', 'ne', 'sa']], Field(min_length=1)] | None = None
    modifier: Annotated[list[Literal['above', 'below', 'code-text', 'contains', 'exact', 'identifier', 'in', 'iterate', 'missing', 'not', 'not-in', 'of-type', 'text', 'text-advanced', 'type']], Field(min_length=1)] | None = None
    chain: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    component: Annotated[list[SearchParameterComponent], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SearchParameter':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class ServiceRequestOrderDetailParameter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    valueQuantity: fhir_types.Quantity | None = None
    valueRatio: fhir_types.Ratio | None = None
    valueRange: fhir_types.Range | None = None
    valueBoolean: StrictBool | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueString: FHIRString | None = None
    valuePeriod: fhir_types.Period | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ServiceRequestOrderDetailParameter':
        _present = sum(1 for _f in ('valueQuantity', 'valueRatio', 'valueRange', 'valueBoolean', 'valueCodeableConcept', 'valueString', 'valuePeriod',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class ServiceRequestOrderDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    parameterFocus: fhir_types.CodeableReference | None = None
    parameter: Annotated[list[ServiceRequestOrderDetailParameter], Field(min_length=1)]
class ServiceRequestPatientInstruction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    instructionMarkdown: StrictStr | None = None
    instructionReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ServiceRequestPatientInstruction':
        _present = sum(1 for _f in ('instructionMarkdown', 'instructionReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('instruction[x] allows at most one value')
        return self
class ServiceRequest(DomainResourceModel):
    resourceType: Literal['ServiceRequest']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiatesUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    replaces: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    requisition: fhir_types.Identifier | None = None
    status: Literal['active', 'completed', 'draft', 'entered-in-error', 'on-hold', 'revoked', 'unknown']
    intent: Literal['directive', 'filler-order', 'instance-order', 'option', 'order', 'original-order', 'plan', 'proposal', 'reflex-order']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    doNotPerform: StrictBool | None = None
    code: fhir_types.CodeableReference | None = None
    orderDetail: Annotated[list[ServiceRequestOrderDetail], Field(min_length=1)] | None = None
    quantityQuantity: fhir_types.Quantity | None = None
    quantityRatio: fhir_types.Ratio | None = None
    quantityRange: fhir_types.Range | None = None
    subject: fhir_types.Reference
    focus: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    encounter: fhir_types.Reference | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrencePeriod: fhir_types.Period | None = None
    occurrenceTiming: fhir_types.Timing | None = None
    asNeededBoolean: StrictBool | None = None
    asNeededCodeableConcept: fhir_types.CodeableConcept | None = None
    authoredOn: FHIRDateTime | None = None
    requester: fhir_types.Reference | None = None
    performerType: fhir_types.CodeableConcept | None = None
    performer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    location: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    insurance: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    specimen: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    bodySite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    bodyStructure: fhir_types.Reference | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    patientInstruction: Annotated[list[ServiceRequestPatientInstruction], Field(min_length=1)] | None = None
    relevantHistory: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ServiceRequest':
        _present = sum(1 for _f in ('quantityQuantity', 'quantityRatio', 'quantityRange',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('quantity[x] allows at most one value')
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrencePeriod', 'occurrenceTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurrence[x] allows at most one value')
        _present = sum(1 for _f in ('asNeededBoolean', 'asNeededCodeableConcept',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('asNeeded[x] allows at most one value')
        return self

class Slot(DomainResourceModel):
    resourceType: Literal['Slot']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    serviceCategory: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    serviceType: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    specialty: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    appointmentType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    schedule: fhir_types.Reference
    status: Literal['busy', 'busy-tentative', 'busy-unavailable', 'entered-in-error', 'free']
    start: FHIRInstant
    end: FHIRInstant
    overbooked: StrictBool | None = None
    comment: FHIRString | None = None

class SpecimenFeature(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    description: FHIRString
class SpecimenCollection(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    collector: fhir_types.Reference | None = None
    collectedDateTime: FHIRDateTime | None = None
    collectedPeriod: fhir_types.Period | None = None
    duration: fhir_types.Duration | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    method: fhir_types.CodeableConcept | None = None
    device: fhir_types.CodeableReference | None = None
    procedure: fhir_types.Reference | None = None
    bodySite: fhir_types.CodeableReference | None = None
    fastingStatusCodeableConcept: fhir_types.CodeableConcept | None = None
    fastingStatusDuration: fhir_types.Duration | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SpecimenCollection':
        _present = sum(1 for _f in ('collectedDateTime', 'collectedPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('collected[x] allows at most one value')
        _present = sum(1 for _f in ('fastingStatusCodeableConcept', 'fastingStatusDuration',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('fastingStatus[x] allows at most one value')
        return self
class SpecimenProcessing(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    method: fhir_types.CodeableConcept | None = None
    additive: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    timeDateTime: FHIRDateTime | None = None
    timePeriod: fhir_types.Period | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SpecimenProcessing':
        _present = sum(1 for _f in ('timeDateTime', 'timePeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('time[x] allows at most one value')
        return self
class SpecimenContainer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    device: fhir_types.Reference
    location: fhir_types.Reference | None = None
    specimenQuantity: fhir_types.SimpleQuantity | None = None
class Specimen(DomainResourceModel):
    resourceType: Literal['Specimen']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    accessionIdentifier: fhir_types.Identifier | None = None
    status: Literal['available', 'entered-in-error', 'unavailable', 'unsatisfactory'] | None = None
    type: fhir_types.CodeableConcept | None = None
    subject: fhir_types.Reference | None = None
    receivedTime: FHIRDateTime | None = None
    parent: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    request: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    combined: Literal['grouped', 'pooled'] | None = None
    role: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    feature: Annotated[list[SpecimenFeature], Field(min_length=1)] | None = None
    collection: SpecimenCollection | None = None
    processing: Annotated[list[SpecimenProcessing], Field(min_length=1)] | None = None
    container: Annotated[list[SpecimenContainer], Field(min_length=1)] | None = None
    condition: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

class SpecimenDefinitionTypeTestedContainerAdditive(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    additiveCodeableConcept: fhir_types.CodeableConcept | None = None
    additiveReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SpecimenDefinitionTypeTestedContainerAdditive':
        _present = sum(1 for _f in ('additiveCodeableConcept', 'additiveReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('additive[x] requires exactly one value')
        return self
class SpecimenDefinitionTypeTestedContainer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    material: fhir_types.CodeableConcept | None = None
    type: fhir_types.CodeableConcept | None = None
    cap: fhir_types.CodeableConcept | None = None
    description: StrictStr | None = None
    capacity: fhir_types.SimpleQuantity | None = None
    minimumVolumeQuantity: fhir_types.SimpleQuantity | None = None
    minimumVolumeString: FHIRString | None = None
    additive: Annotated[list[SpecimenDefinitionTypeTestedContainerAdditive], Field(min_length=1)] | None = None
    preparation: StrictStr | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SpecimenDefinitionTypeTestedContainer':
        _present = sum(1 for _f in ('minimumVolumeQuantity', 'minimumVolumeString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('minimumVolume[x] allows at most one value')
        return self
class SpecimenDefinitionTypeTestedHandling(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    temperatureQualifier: fhir_types.CodeableConcept | None = None
    temperatureRange: fhir_types.Range | None = None
    maxDuration: fhir_types.Duration | None = None
    instruction: StrictStr | None = None
class SpecimenDefinitionTypeTested(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    isDerived: StrictBool | None = None
    type: fhir_types.CodeableConcept | None = None
    preference: Literal['alternate', 'preferred']
    container: SpecimenDefinitionTypeTestedContainer | None = None
    requirement: StrictStr | None = None
    retentionTime: fhir_types.Duration | None = None
    singleUse: StrictBool | None = None
    rejectionCriterion: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    handling: Annotated[list[SpecimenDefinitionTypeTestedHandling], Field(min_length=1)] | None = None
    testingDestination: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class SpecimenDefinition(DomainResourceModel):
    resourceType: Literal['SpecimenDefinition']
    url: StrictStr | None = None
    identifier: fhir_types.Identifier | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    derivedFromCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    derivedFromUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    subjectCodeableConcept: fhir_types.CodeableConcept | None = None
    subjectReference: fhir_types.Reference | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    typeCollected: fhir_types.CodeableConcept | None = None
    patientPreparation: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    timeAspect: FHIRString | None = None
    collection: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    typeTested: Annotated[list[SpecimenDefinitionTypeTested], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SpecimenDefinition':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        _present = sum(1 for _f in ('subjectCodeableConcept', 'subjectReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('subject[x] allows at most one value')
        return self

class StructureDefinitionMapping(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identity: FHIRId
    uri: StrictStr | None = None
    name: FHIRString | None = None
    comment: FHIRString | None = None
class StructureDefinitionContext(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['element', 'extension', 'fhirpath']
    expression: FHIRString
class StructureDefinitionSnapshot(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    element: Annotated[list[fhir_types.ElementDefinition], Field(min_length=1)]
class StructureDefinitionDifferential(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    element: Annotated[list[fhir_types.ElementDefinition], Field(min_length=1)]
class StructureDefinition(DomainResourceModel):
    resourceType: Literal['StructureDefinition']
    url: StrictStr
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    keyword: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    fhirVersion: Literal['0.0', '0.0.80', '0.0.81', '0.0.82', '0.01', '0.05', '0.06', '0.11', '0.4', '0.4.0', '0.5', '0.5.0', '1.0', '1.0.0', '1.0.1', '1.0.2', '1.1', '1.1.0', '1.4', '1.4.0', '1.6', '1.6.0', '1.8', '1.8.0', '3.0', '3.0.0', '3.0.1', '3.0.2', '3.3', '3.3.0', '3.5', '3.5.0', '4.0', '4.0.0', '4.0.1', '4.1', '4.1.0', '4.2', '4.2.0', '4.3', '4.3.0', '4.3.0-cibuild', '4.3.0-snapshot1', '4.4', '4.4.0', '4.5', '4.5.0', '4.6', '4.6.0', '5.0', '5.0.0', '5.0.0-ballot', '5.0.0-cibuild', '5.0.0-draft-final', '5.0.0-snapshot1', '5.0.0-snapshot2', '5.0.0-snapshot3'] | None = None
    mapping: Annotated[list[StructureDefinitionMapping], Field(min_length=1)] | None = None
    kind: Literal['complex-type', 'logical', 'primitive-type', 'resource']
    abstract: StrictBool
    context: Annotated[list[StructureDefinitionContext], Field(min_length=1)] | None = None
    contextInvariant: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    type: StrictStr
    baseDefinition: StrictStr | None = None
    derivation: Literal['constraint', 'specialization'] | None = None
    snapshot: StructureDefinitionSnapshot | None = None
    differential: StructureDefinitionDifferential | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'StructureDefinition':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class StructureMapStructure(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    url: StrictStr
    mode: Literal['produced', 'queried', 'source', 'target']
    alias: FHIRString | None = None
    documentation: FHIRString | None = None
class StructureMapConst(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRId | None = None
    value: FHIRString | None = None
class StructureMapGroupInput(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRId
    type: FHIRString | None = None
    mode: Literal['source', 'target']
    documentation: FHIRString | None = None
class StructureMapGroupRuleSource(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    context: FHIRId
    min: FHIRInteger | None = None
    max: FHIRString | None = None
    type: FHIRString | None = None
    defaultValue: FHIRString | None = None
    element: FHIRString | None = None
    listMode: Literal['first', 'last', 'not_first', 'not_last', 'only_one'] | None = None
    variable: FHIRId | None = None
    condition: FHIRString | None = None
    check: FHIRString | None = None
    logMessage: FHIRString | None = None
class StructureMapGroupRuleTargetParameter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    valueId: FHIRId | None = None
    valueString: FHIRString | None = None
    valueBoolean: StrictBool | None = None
    valueInteger: FHIRInteger | None = None
    valueDecimal: FHIRDecimal | None = None
    valueDate: FHIRDate | None = None
    valueTime: FHIRTime | None = None
    valueDateTime: FHIRDateTime | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'StructureMapGroupRuleTargetParameter':
        _present = sum(1 for _f in ('valueId', 'valueString', 'valueBoolean', 'valueInteger', 'valueDecimal', 'valueDate', 'valueTime', 'valueDateTime',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class StructureMapGroupRuleTarget(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    context: FHIRString | None = None
    element: FHIRString | None = None
    variable: FHIRId | None = None
    listMode: Annotated[list[Literal['first', 'last', 'share', 'single']], Field(min_length=1)] | None = None
    listRuleId: FHIRId | None = None
    transform: Literal['append', 'c', 'cast', 'cc', 'copy', 'cp', 'create', 'dateOp', 'escape', 'evaluate', 'id', 'pointer', 'qty', 'reference', 'translate', 'truncate', 'uuid'] | None = None
    parameter: Annotated[list[StructureMapGroupRuleTargetParameter], Field(min_length=1)] | None = None
class StructureMapGroupRuleDependent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRId
    parameter: Annotated[list[StructureMapGroupRuleTargetParameter], Field(min_length=1)]
class StructureMapGroupRule(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRId | None = None
    source: Annotated[list[StructureMapGroupRuleSource], Field(min_length=1)]
    target: Annotated[list[StructureMapGroupRuleTarget], Field(min_length=1)] | None = None
    rule: Annotated[list[StructureMapGroupRule], Field(min_length=1)] | None = None
    dependent: Annotated[list[StructureMapGroupRuleDependent], Field(min_length=1)] | None = None
    documentation: FHIRString | None = None
class StructureMapGroup(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRId
    extends: FHIRId | None = None
    typeMode: Literal['type-and-types', 'types'] | None = None
    documentation: FHIRString | None = None
    input: Annotated[list[StructureMapGroupInput], Field(min_length=1)]
    rule: Annotated[list[StructureMapGroupRule], Field(min_length=1)] | None = None
class StructureMap(DomainResourceModel):
    resourceType: Literal['StructureMap']
    url: StrictStr
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    structure: Annotated[list[StructureMapStructure], Field(min_length=1)] | None = None
    import_: Annotated[list[StrictStr], Field(min_length=1)] | None = Field(default=None, alias='import')
    const: Annotated[list[StructureMapConst], Field(min_length=1)] | None = None
    group: Annotated[list[StructureMapGroup], Field(min_length=1)]

    @model_validator(mode='after')
    def _check_choices(self) -> 'StructureMap':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class SubscriptionFilterBy(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    resourceType: StrictStr | None = None
    filterParameter: FHIRString
    comparator: Literal['ap', 'eb', 'eq', 'ge', 'gt', 'le', 'lt', 'ne', 'sa'] | None = None
    modifier: Literal['above', 'below', 'code-text', 'contains', 'exact', 'identifier', 'in', 'iterate', 'missing', 'not', 'not-in', 'of-type', 'text', 'text-advanced', 'type'] | None = None
    value: FHIRString
class SubscriptionParameter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    value: FHIRString
class Subscription(DomainResourceModel):
    resourceType: Literal['Subscription']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    status: Literal['active', 'entered-in-error', 'error', 'off', 'requested']
    topic: StrictStr
    contact: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    end: FHIRInstant | None = None
    managingEntity: fhir_types.Reference | None = None
    reason: FHIRString | None = None
    filterBy: Annotated[list[SubscriptionFilterBy], Field(min_length=1)] | None = None
    channelType: fhir_types.Coding
    endpoint: StrictStr | None = None
    parameter: Annotated[list[SubscriptionParameter], Field(min_length=1)] | None = None
    heartbeatPeriod: FHIRUnsignedInt | None = None
    timeout: FHIRUnsignedInt | None = None
    contentType: FHIRCode | None = None
    content: Literal['empty', 'full-resource', 'id-only'] | None = None
    maxCount: FHIRPositiveInt | None = None

class SubscriptionStatusNotificationEvent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    eventNumber: FHIRInteger64
    timestamp: FHIRInstant | None = None
    focus: fhir_types.Reference | None = None
    additionalContext: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class SubscriptionStatus(DomainResourceModel):
    resourceType: Literal['SubscriptionStatus']
    status: Literal['active', 'entered-in-error', 'error', 'off', 'requested'] | None = None
    type: Literal['event-notification', 'handshake', 'heartbeat', 'query-event', 'query-status']
    eventsSinceSubscriptionStart: FHIRInteger64 | None = None
    notificationEvent: Annotated[list[SubscriptionStatusNotificationEvent], Field(min_length=1)] | None = None
    subscription: fhir_types.Reference
    topic: StrictStr | None = None
    error: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None

class SubscriptionTopicResourceTriggerQueryCriteria(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    previous: FHIRString | None = None
    resultForCreate: Literal['test-fails', 'test-passes'] | None = None
    current: FHIRString | None = None
    resultForDelete: Literal['test-fails', 'test-passes'] | None = None
    requireBoth: StrictBool | None = None
class SubscriptionTopicResourceTrigger(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    resource: StrictStr
    supportedInteraction: Annotated[list[Literal['create', 'delete', 'update']], Field(min_length=1)] | None = None
    queryCriteria: SubscriptionTopicResourceTriggerQueryCriteria | None = None
    fhirPathCriteria: FHIRString | None = None
class SubscriptionTopicEventTrigger(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    event: fhir_types.CodeableConcept
    resource: StrictStr
class SubscriptionTopicCanFilterBy(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    resource: StrictStr | None = None
    filterParameter: FHIRString
    filterDefinition: StrictStr | None = None
    comparator: Annotated[list[Literal['ap', 'eb', 'eq', 'ge', 'gt', 'le', 'lt', 'ne', 'sa']], Field(min_length=1)] | None = None
    modifier: Annotated[list[Literal['above', 'below', 'code-text', 'contains', 'exact', 'identifier', 'in', 'iterate', 'missing', 'not', 'not-in', 'of-type', 'text', 'text-advanced', 'type']], Field(min_length=1)] | None = None
class SubscriptionTopicNotificationShape(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    resource: StrictStr
    include: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    revInclude: Annotated[list[FHIRString], Field(min_length=1)] | None = None
class SubscriptionTopic(DomainResourceModel):
    resourceType: Literal['SubscriptionTopic']
    url: StrictStr
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    derivedFrom: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    resourceTrigger: Annotated[list[SubscriptionTopicResourceTrigger], Field(min_length=1)] | None = None
    eventTrigger: Annotated[list[SubscriptionTopicEventTrigger], Field(min_length=1)] | None = None
    canFilterBy: Annotated[list[SubscriptionTopicCanFilterBy], Field(min_length=1)] | None = None
    notificationShape: Annotated[list[SubscriptionTopicNotificationShape], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SubscriptionTopic':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class SubstanceIngredient(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    quantity: fhir_types.Ratio | None = None
    substanceCodeableConcept: fhir_types.CodeableConcept | None = None
    substanceReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SubstanceIngredient':
        _present = sum(1 for _f in ('substanceCodeableConcept', 'substanceReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('substance[x] requires exactly one value')
        return self
class Substance(DomainResourceModel):
    resourceType: Literal['Substance']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instance: StrictBool
    status: Literal['active', 'entered-in-error', 'inactive'] | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableReference
    description: StrictStr | None = None
    expiry: FHIRDateTime | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    ingredient: Annotated[list[SubstanceIngredient], Field(min_length=1)] | None = None

class SubstanceDefinitionMoiety(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    role: fhir_types.CodeableConcept | None = None
    identifier: fhir_types.Identifier | None = None
    name: FHIRString | None = None
    stereochemistry: fhir_types.CodeableConcept | None = None
    opticalActivity: fhir_types.CodeableConcept | None = None
    molecularFormula: FHIRString | None = None
    amountQuantity: fhir_types.Quantity | None = None
    amountString: FHIRString | None = None
    measurementType: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SubstanceDefinitionMoiety':
        _present = sum(1 for _f in ('amountQuantity', 'amountString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('amount[x] allows at most one value')
        return self
class SubstanceDefinitionCharacterization(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    technique: fhir_types.CodeableConcept | None = None
    form: fhir_types.CodeableConcept | None = None
    description: StrictStr | None = None
    file: Annotated[list[fhir_types.Attachment], Field(min_length=1)] | None = None
class SubstanceDefinitionProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueDate: FHIRDate | None = None
    valueBoolean: StrictBool | None = None
    valueAttachment: fhir_types.Attachment | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SubstanceDefinitionProperty':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueQuantity', 'valueDate', 'valueBoolean', 'valueAttachment',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class SubstanceDefinitionMolecularWeight(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    method: fhir_types.CodeableConcept | None = None
    type: fhir_types.CodeableConcept | None = None
    amount: fhir_types.Quantity
class SubstanceDefinitionStructureRepresentation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    representation: FHIRString | None = None
    format: fhir_types.CodeableConcept | None = None
    document: fhir_types.Reference | None = None
class SubstanceDefinitionStructure(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    stereochemistry: fhir_types.CodeableConcept | None = None
    opticalActivity: fhir_types.CodeableConcept | None = None
    molecularFormula: FHIRString | None = None
    molecularFormulaByMoiety: FHIRString | None = None
    molecularWeight: SubstanceDefinitionMolecularWeight | None = None
    technique: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    sourceDocument: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    representation: Annotated[list[SubstanceDefinitionStructureRepresentation], Field(min_length=1)] | None = None
class SubstanceDefinitionCode(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    status: fhir_types.CodeableConcept | None = None
    statusDate: FHIRDateTime | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    source: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class SubstanceDefinitionNameOfficial(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    authority: fhir_types.CodeableConcept | None = None
    status: fhir_types.CodeableConcept | None = None
    date: FHIRDateTime | None = None
class SubstanceDefinitionName(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    type: fhir_types.CodeableConcept | None = None
    status: fhir_types.CodeableConcept | None = None
    preferred: StrictBool | None = None
    language: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    domain: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    synonym: Annotated[list[SubstanceDefinitionName], Field(min_length=1)] | None = None
    translation: Annotated[list[SubstanceDefinitionName], Field(min_length=1)] | None = None
    official: Annotated[list[SubstanceDefinitionNameOfficial], Field(min_length=1)] | None = None
    source: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class SubstanceDefinitionRelationship(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    substanceDefinitionReference: fhir_types.Reference | None = None
    substanceDefinitionCodeableConcept: fhir_types.CodeableConcept | None = None
    type: fhir_types.CodeableConcept
    isDefining: StrictBool | None = None
    amountQuantity: fhir_types.Quantity | None = None
    amountRatio: fhir_types.Ratio | None = None
    amountString: FHIRString | None = None
    ratioHighLimitAmount: fhir_types.Ratio | None = None
    comparator: fhir_types.CodeableConcept | None = None
    source: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SubstanceDefinitionRelationship':
        _present = sum(1 for _f in ('substanceDefinitionReference', 'substanceDefinitionCodeableConcept',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('substanceDefinition[x] allows at most one value')
        _present = sum(1 for _f in ('amountQuantity', 'amountRatio', 'amountString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('amount[x] allows at most one value')
        return self
class SubstanceDefinitionSourceMaterial(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    genus: fhir_types.CodeableConcept | None = None
    species: fhir_types.CodeableConcept | None = None
    part: fhir_types.CodeableConcept | None = None
    countryOfOrigin: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class SubstanceDefinition(DomainResourceModel):
    resourceType: Literal['SubstanceDefinition']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    status: fhir_types.CodeableConcept | None = None
    classification: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    domain: fhir_types.CodeableConcept | None = None
    grade: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    informationSource: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    manufacturer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    supplier: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    moiety: Annotated[list[SubstanceDefinitionMoiety], Field(min_length=1)] | None = None
    characterization: Annotated[list[SubstanceDefinitionCharacterization], Field(min_length=1)] | None = None
    property: Annotated[list[SubstanceDefinitionProperty], Field(min_length=1)] | None = None
    referenceInformation: fhir_types.Reference | None = None
    molecularWeight: Annotated[list[SubstanceDefinitionMolecularWeight], Field(min_length=1)] | None = None
    structure: SubstanceDefinitionStructure | None = None
    code: Annotated[list[SubstanceDefinitionCode], Field(min_length=1)] | None = None
    name: Annotated[list[SubstanceDefinitionName], Field(min_length=1)] | None = None
    relationship: Annotated[list[SubstanceDefinitionRelationship], Field(min_length=1)] | None = None
    nucleicAcid: fhir_types.Reference | None = None
    polymer: fhir_types.Reference | None = None
    protein: fhir_types.Reference | None = None
    sourceMaterial: SubstanceDefinitionSourceMaterial | None = None

class SubstanceNucleicAcidSubunitLinkage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    connectivity: FHIRString | None = None
    identifier: fhir_types.Identifier | None = None
    name: FHIRString | None = None
    residueSite: FHIRString | None = None
class SubstanceNucleicAcidSubunitSugar(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: fhir_types.Identifier | None = None
    name: FHIRString | None = None
    residueSite: FHIRString | None = None
class SubstanceNucleicAcidSubunit(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    subunit: FHIRInteger | None = None
    sequence: FHIRString | None = None
    length: FHIRInteger | None = None
    sequenceAttachment: fhir_types.Attachment | None = None
    fivePrime: fhir_types.CodeableConcept | None = None
    threePrime: fhir_types.CodeableConcept | None = None
    linkage: Annotated[list[SubstanceNucleicAcidSubunitLinkage], Field(min_length=1)] | None = None
    sugar: Annotated[list[SubstanceNucleicAcidSubunitSugar], Field(min_length=1)] | None = None
class SubstanceNucleicAcid(DomainResourceModel):
    resourceType: Literal['SubstanceNucleicAcid']
    sequenceType: fhir_types.CodeableConcept | None = None
    numberOfSubunits: FHIRInteger | None = None
    areaOfHybridisation: FHIRString | None = None
    oligoNucleotideType: fhir_types.CodeableConcept | None = None
    subunit: Annotated[list[SubstanceNucleicAcidSubunit], Field(min_length=1)] | None = None

class SubstancePolymerMonomerSetStartingMaterial(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    isDefining: StrictBool | None = None
    amount: fhir_types.Quantity | None = None
class SubstancePolymerMonomerSet(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    ratioType: fhir_types.CodeableConcept | None = None
    startingMaterial: Annotated[list[SubstancePolymerMonomerSetStartingMaterial], Field(min_length=1)] | None = None
class SubstancePolymerRepeatRepeatUnitDegreeOfPolymerisation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    average: FHIRInteger | None = None
    low: FHIRInteger | None = None
    high: FHIRInteger | None = None
class SubstancePolymerRepeatRepeatUnitStructuralRepresentation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    representation: FHIRString | None = None
    format: fhir_types.CodeableConcept | None = None
    attachment: fhir_types.Attachment | None = None
class SubstancePolymerRepeatRepeatUnit(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    unit: FHIRString | None = None
    orientation: fhir_types.CodeableConcept | None = None
    amount: FHIRInteger | None = None
    degreeOfPolymerisation: Annotated[list[SubstancePolymerRepeatRepeatUnitDegreeOfPolymerisation], Field(min_length=1)] | None = None
    structuralRepresentation: Annotated[list[SubstancePolymerRepeatRepeatUnitStructuralRepresentation], Field(min_length=1)] | None = None
class SubstancePolymerRepeat(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    averageMolecularFormula: FHIRString | None = None
    repeatUnitAmountType: fhir_types.CodeableConcept | None = None
    repeatUnit: Annotated[list[SubstancePolymerRepeatRepeatUnit], Field(min_length=1)] | None = None
class SubstancePolymer(DomainResourceModel):
    resourceType: Literal['SubstancePolymer']
    identifier: fhir_types.Identifier | None = None
    class_: fhir_types.CodeableConcept | None = Field(default=None, alias='class')
    geometry: fhir_types.CodeableConcept | None = None
    copolymerConnectivity: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    modification: FHIRString | None = None
    monomerSet: Annotated[list[SubstancePolymerMonomerSet], Field(min_length=1)] | None = None
    repeat: Annotated[list[SubstancePolymerRepeat], Field(min_length=1)] | None = None

class SubstanceProteinSubunit(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    subunit: FHIRInteger | None = None
    sequence: FHIRString | None = None
    length: FHIRInteger | None = None
    sequenceAttachment: fhir_types.Attachment | None = None
    nTerminalModificationId: fhir_types.Identifier | None = None
    nTerminalModification: FHIRString | None = None
    cTerminalModificationId: fhir_types.Identifier | None = None
    cTerminalModification: FHIRString | None = None
class SubstanceProtein(DomainResourceModel):
    resourceType: Literal['SubstanceProtein']
    sequenceType: fhir_types.CodeableConcept | None = None
    numberOfSubunits: FHIRInteger | None = None
    disulfideLinkage: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    subunit: Annotated[list[SubstanceProteinSubunit], Field(min_length=1)] | None = None

class SubstanceReferenceInformationGene(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    geneSequenceOrigin: fhir_types.CodeableConcept | None = None
    gene: fhir_types.CodeableConcept | None = None
    source: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class SubstanceReferenceInformationGeneElement(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    element: fhir_types.Identifier | None = None
    source: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class SubstanceReferenceInformationTarget(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    target: fhir_types.Identifier | None = None
    type: fhir_types.CodeableConcept | None = None
    interaction: fhir_types.CodeableConcept | None = None
    organism: fhir_types.CodeableConcept | None = None
    organismType: fhir_types.CodeableConcept | None = None
    amountQuantity: fhir_types.Quantity | None = None
    amountRange: fhir_types.Range | None = None
    amountString: FHIRString | None = None
    amountType: fhir_types.CodeableConcept | None = None
    source: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SubstanceReferenceInformationTarget':
        _present = sum(1 for _f in ('amountQuantity', 'amountRange', 'amountString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('amount[x] allows at most one value')
        return self
class SubstanceReferenceInformation(DomainResourceModel):
    resourceType: Literal['SubstanceReferenceInformation']
    comment: FHIRString | None = None
    gene: Annotated[list[SubstanceReferenceInformationGene], Field(min_length=1)] | None = None
    geneElement: Annotated[list[SubstanceReferenceInformationGeneElement], Field(min_length=1)] | None = None
    target: Annotated[list[SubstanceReferenceInformationTarget], Field(min_length=1)] | None = None

class SubstanceSourceMaterialFractionDescription(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    fraction: FHIRString | None = None
    materialType: fhir_types.CodeableConcept | None = None
class SubstanceSourceMaterialOrganismAuthor(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    authorType: fhir_types.CodeableConcept | None = None
    authorDescription: FHIRString | None = None
class SubstanceSourceMaterialOrganismHybrid(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    maternalOrganismId: FHIRString | None = None
    maternalOrganismName: FHIRString | None = None
    paternalOrganismId: FHIRString | None = None
    paternalOrganismName: FHIRString | None = None
    hybridType: fhir_types.CodeableConcept | None = None
class SubstanceSourceMaterialOrganismOrganismGeneral(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    kingdom: fhir_types.CodeableConcept | None = None
    phylum: fhir_types.CodeableConcept | None = None
    class_: fhir_types.CodeableConcept | None = Field(default=None, alias='class')
    order: fhir_types.CodeableConcept | None = None
class SubstanceSourceMaterialOrganism(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    family: fhir_types.CodeableConcept | None = None
    genus: fhir_types.CodeableConcept | None = None
    species: fhir_types.CodeableConcept | None = None
    intraspecificType: fhir_types.CodeableConcept | None = None
    intraspecificDescription: FHIRString | None = None
    author: Annotated[list[SubstanceSourceMaterialOrganismAuthor], Field(min_length=1)] | None = None
    hybrid: SubstanceSourceMaterialOrganismHybrid | None = None
    organismGeneral: SubstanceSourceMaterialOrganismOrganismGeneral | None = None
class SubstanceSourceMaterialPartDescription(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    part: fhir_types.CodeableConcept | None = None
    partLocation: fhir_types.CodeableConcept | None = None
class SubstanceSourceMaterial(DomainResourceModel):
    resourceType: Literal['SubstanceSourceMaterial']
    sourceMaterialClass: fhir_types.CodeableConcept | None = None
    sourceMaterialType: fhir_types.CodeableConcept | None = None
    sourceMaterialState: fhir_types.CodeableConcept | None = None
    organismId: fhir_types.Identifier | None = None
    organismName: FHIRString | None = None
    parentSubstanceId: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    parentSubstanceName: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    countryOfOrigin: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    geographicalLocation: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    developmentStage: fhir_types.CodeableConcept | None = None
    fractionDescription: Annotated[list[SubstanceSourceMaterialFractionDescription], Field(min_length=1)] | None = None
    organism: SubstanceSourceMaterialOrganism | None = None
    partDescription: Annotated[list[SubstanceSourceMaterialPartDescription], Field(min_length=1)] | None = None

class SupplyDeliverySuppliedItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    itemCodeableConcept: fhir_types.CodeableConcept | None = None
    itemReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SupplyDeliverySuppliedItem':
        _present = sum(1 for _f in ('itemCodeableConcept', 'itemReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('item[x] allows at most one value')
        return self
class SupplyDelivery(DomainResourceModel):
    resourceType: Literal['SupplyDelivery']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['abandoned', 'completed', 'entered-in-error', 'in-progress'] | None = None
    patient: fhir_types.Reference | None = None
    type: fhir_types.CodeableConcept | None = None
    suppliedItem: Annotated[list[SupplyDeliverySuppliedItem], Field(min_length=1)] | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrencePeriod: fhir_types.Period | None = None
    occurrenceTiming: fhir_types.Timing | None = None
    supplier: fhir_types.Reference | None = None
    destination: fhir_types.Reference | None = None
    receiver: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SupplyDelivery':
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrencePeriod', 'occurrenceTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurrence[x] allows at most one value')
        return self

class SupplyRequestParameter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    valueBoolean: StrictBool | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SupplyRequestParameter':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueQuantity', 'valueRange', 'valueBoolean',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class SupplyRequest(DomainResourceModel):
    resourceType: Literal['SupplyRequest']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'completed', 'draft', 'entered-in-error', 'suspended', 'unknown'] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept | None = None
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    deliverFor: fhir_types.Reference | None = None
    item: fhir_types.CodeableReference
    quantity: fhir_types.Quantity
    parameter: Annotated[list[SupplyRequestParameter], Field(min_length=1)] | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrencePeriod: fhir_types.Period | None = None
    occurrenceTiming: fhir_types.Timing | None = None
    authoredOn: FHIRDateTime | None = None
    requester: fhir_types.Reference | None = None
    supplier: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    deliverFrom: fhir_types.Reference | None = None
    deliverTo: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SupplyRequest':
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrencePeriod', 'occurrenceTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurrence[x] allows at most one value')
        return self

class TaskPerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class TaskRestriction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    repetitions: FHIRPositiveInt | None = None
    period: fhir_types.Period | None = None
    recipient: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class TaskInput(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueBase64Binary: StrictStr | None = None
    valueBoolean: StrictBool | None = None
    valueCanonical: StrictStr | None = None
    valueCode: FHIRCode | None = None
    valueDate: FHIRDate | None = None
    valueDateTime: FHIRDateTime | None = None
    valueDecimal: FHIRDecimal | None = None
    valueId: FHIRId | None = None
    valueInstant: FHIRInstant | None = None
    valueInteger: FHIRInteger | None = None
    valueInteger64: FHIRInteger64 | None = None
    valueMarkdown: StrictStr | None = None
    valueOid: StrictStr | None = None
    valuePositiveInt: FHIRPositiveInt | None = None
    valueString: FHIRString | None = None
    valueTime: FHIRTime | None = None
    valueUnsignedInt: FHIRUnsignedInt | None = None
    valueUri: StrictStr | None = None
    valueUrl: StrictStr | None = None
    valueUuid: StrictStr | None = None
    valueAddress: fhir_types.Address | None = None
    valueAge: fhir_types.Age | None = None
    valueAnnotation: fhir_types.Annotation | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueCodeableReference: fhir_types.CodeableReference | None = None
    valueCoding: fhir_types.Coding | None = None
    valueContactPoint: fhir_types.ContactPoint | None = None
    valueCount: fhir_types.Count | None = None
    valueDistance: fhir_types.Distance | None = None
    valueDuration: fhir_types.Duration | None = None
    valueHumanName: fhir_types.HumanName | None = None
    valueIdentifier: fhir_types.Identifier | None = None
    valueMoney: fhir_types.Money | None = None
    valuePeriod: fhir_types.Period | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    valueRatio: fhir_types.Ratio | None = None
    valueRatioRange: fhir_types.RatioRange | None = None
    valueReference: fhir_types.Reference | None = None
    valueSampledData: fhir_types.SampledData | None = None
    valueSignature: fhir_types.Signature | None = None
    valueTiming: fhir_types.Timing | None = None
    valueContactDetail: fhir_types.ContactDetail | None = None
    valueDataRequirement: fhir_types.DataRequirement | None = None
    valueExpression: fhir_types.Expression | None = None
    valueParameterDefinition: fhir_types.ParameterDefinition | None = None
    valueRelatedArtifact: fhir_types.RelatedArtifact | None = None
    valueTriggerDefinition: fhir_types.TriggerDefinition | None = None
    valueUsageContext: fhir_types.UsageContext | None = None
    valueAvailability: fhir_types.Availability | None = None
    valueExtendedContactDetail: fhir_types.ExtendedContactDetail | None = None
    valueDosage: fhir_types.Dosage | None = None
    valueMeta: fhir_types.Meta | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'TaskInput':
        _present = sum(1 for _f in ('valueBase64Binary', 'valueBoolean', 'valueCanonical', 'valueCode', 'valueDate', 'valueDateTime', 'valueDecimal', 'valueId', 'valueInstant', 'valueInteger', 'valueInteger64', 'valueMarkdown', 'valueOid', 'valuePositiveInt', 'valueString', 'valueTime', 'valueUnsignedInt', 'valueUri', 'valueUrl', 'valueUuid', 'valueAddress', 'valueAge', 'valueAnnotation', 'valueAttachment', 'valueCodeableConcept', 'valueCodeableReference', 'valueCoding', 'valueContactPoint', 'valueCount', 'valueDistance', 'valueDuration', 'valueHumanName', 'valueIdentifier', 'valueMoney', 'valuePeriod', 'valueQuantity', 'valueRange', 'valueRatio', 'valueRatioRange', 'valueReference', 'valueSampledData', 'valueSignature', 'valueTiming', 'valueContactDetail', 'valueDataRequirement', 'valueExpression', 'valueParameterDefinition', 'valueRelatedArtifact', 'valueTriggerDefinition', 'valueUsageContext', 'valueAvailability', 'valueExtendedContactDetail', 'valueDosage', 'valueMeta',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class TaskOutput(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueBase64Binary: StrictStr | None = None
    valueBoolean: StrictBool | None = None
    valueCanonical: StrictStr | None = None
    valueCode: FHIRCode | None = None
    valueDate: FHIRDate | None = None
    valueDateTime: FHIRDateTime | None = None
    valueDecimal: FHIRDecimal | None = None
    valueId: FHIRId | None = None
    valueInstant: FHIRInstant | None = None
    valueInteger: FHIRInteger | None = None
    valueInteger64: FHIRInteger64 | None = None
    valueMarkdown: StrictStr | None = None
    valueOid: StrictStr | None = None
    valuePositiveInt: FHIRPositiveInt | None = None
    valueString: FHIRString | None = None
    valueTime: FHIRTime | None = None
    valueUnsignedInt: FHIRUnsignedInt | None = None
    valueUri: StrictStr | None = None
    valueUrl: StrictStr | None = None
    valueUuid: StrictStr | None = None
    valueAddress: fhir_types.Address | None = None
    valueAge: fhir_types.Age | None = None
    valueAnnotation: fhir_types.Annotation | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueCodeableReference: fhir_types.CodeableReference | None = None
    valueCoding: fhir_types.Coding | None = None
    valueContactPoint: fhir_types.ContactPoint | None = None
    valueCount: fhir_types.Count | None = None
    valueDistance: fhir_types.Distance | None = None
    valueDuration: fhir_types.Duration | None = None
    valueHumanName: fhir_types.HumanName | None = None
    valueIdentifier: fhir_types.Identifier | None = None
    valueMoney: fhir_types.Money | None = None
    valuePeriod: fhir_types.Period | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    valueRatio: fhir_types.Ratio | None = None
    valueRatioRange: fhir_types.RatioRange | None = None
    valueReference: fhir_types.Reference | None = None
    valueSampledData: fhir_types.SampledData | None = None
    valueSignature: fhir_types.Signature | None = None
    valueTiming: fhir_types.Timing | None = None
    valueContactDetail: fhir_types.ContactDetail | None = None
    valueDataRequirement: fhir_types.DataRequirement | None = None
    valueExpression: fhir_types.Expression | None = None
    valueParameterDefinition: fhir_types.ParameterDefinition | None = None
    valueRelatedArtifact: fhir_types.RelatedArtifact | None = None
    valueTriggerDefinition: fhir_types.TriggerDefinition | None = None
    valueUsageContext: fhir_types.UsageContext | None = None
    valueAvailability: fhir_types.Availability | None = None
    valueExtendedContactDetail: fhir_types.ExtendedContactDetail | None = None
    valueDosage: fhir_types.Dosage | None = None
    valueMeta: fhir_types.Meta | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'TaskOutput':
        _present = sum(1 for _f in ('valueBase64Binary', 'valueBoolean', 'valueCanonical', 'valueCode', 'valueDate', 'valueDateTime', 'valueDecimal', 'valueId', 'valueInstant', 'valueInteger', 'valueInteger64', 'valueMarkdown', 'valueOid', 'valuePositiveInt', 'valueString', 'valueTime', 'valueUnsignedInt', 'valueUri', 'valueUrl', 'valueUuid', 'valueAddress', 'valueAge', 'valueAnnotation', 'valueAttachment', 'valueCodeableConcept', 'valueCodeableReference', 'valueCoding', 'valueContactPoint', 'valueCount', 'valueDistance', 'valueDuration', 'valueHumanName', 'valueIdentifier', 'valueMoney', 'valuePeriod', 'valueQuantity', 'valueRange', 'valueRatio', 'valueRatioRange', 'valueReference', 'valueSampledData', 'valueSignature', 'valueTiming', 'valueContactDetail', 'valueDataRequirement', 'valueExpression', 'valueParameterDefinition', 'valueRelatedArtifact', 'valueTriggerDefinition', 'valueUsageContext', 'valueAvailability', 'valueExtendedContactDetail', 'valueDosage', 'valueMeta',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class Task(DomainResourceModel):
    resourceType: Literal['Task']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: StrictStr | None = None
    instantiatesUri: StrictStr | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    groupIdentifier: fhir_types.Identifier | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['accepted', 'cancelled', 'completed', 'draft', 'entered-in-error', 'failed', 'in-progress', 'on-hold', 'ready', 'received', 'rejected', 'requested']
    statusReason: fhir_types.CodeableReference | None = None
    businessStatus: fhir_types.CodeableConcept | None = None
    intent: Literal['filler-order', 'instance-order', 'option', 'order', 'original-order', 'plan', 'proposal', 'reflex-order', 'unknown']
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    doNotPerform: StrictBool | None = None
    code: fhir_types.CodeableConcept | None = None
    description: FHIRString | None = None
    focus: fhir_types.Reference | None = None
    for_: fhir_types.Reference | None = Field(default=None, alias='for')
    encounter: fhir_types.Reference | None = None
    requestedPeriod: fhir_types.Period | None = None
    executionPeriod: fhir_types.Period | None = None
    authoredOn: FHIRDateTime | None = None
    lastModified: FHIRDateTime | None = None
    requester: fhir_types.Reference | None = None
    requestedPerformer: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    owner: fhir_types.Reference | None = None
    performer: Annotated[list[TaskPerformer], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    reason: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    insurance: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    relevantHistory: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    restriction: TaskRestriction | None = None
    input: Annotated[list[TaskInput], Field(min_length=1)] | None = None
    output: Annotated[list[TaskOutput], Field(min_length=1)] | None = None

class TerminologyCapabilitiesSoftware(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    version: FHIRString | None = None
class TerminologyCapabilitiesImplementation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: FHIRString
    url: StrictStr | None = None
class TerminologyCapabilitiesCodeSystemVersionFilter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    op: Annotated[list[FHIRCode], Field(min_length=1)]
class TerminologyCapabilitiesCodeSystemVersion(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRString | None = None
    isDefault: StrictBool | None = None
    compositional: StrictBool | None = None
    language: Annotated[list[FHIRCode], Field(min_length=1)] | None = None
    filter: Annotated[list[TerminologyCapabilitiesCodeSystemVersionFilter], Field(min_length=1)] | None = None
    property: Annotated[list[FHIRCode], Field(min_length=1)] | None = None
class TerminologyCapabilitiesCodeSystem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    uri: StrictStr | None = None
    version: Annotated[list[TerminologyCapabilitiesCodeSystemVersion], Field(min_length=1)] | None = None
    content: Literal['complete', 'example', 'fragment', 'not-present', 'supplement']
    subsumption: StrictBool | None = None
class TerminologyCapabilitiesExpansionParameter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRCode
    documentation: FHIRString | None = None
class TerminologyCapabilitiesExpansion(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    hierarchical: StrictBool | None = None
    paging: StrictBool | None = None
    incomplete: StrictBool | None = None
    parameter: Annotated[list[TerminologyCapabilitiesExpansionParameter], Field(min_length=1)] | None = None
    textFilter: StrictStr | None = None
class TerminologyCapabilitiesValidateCode(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    translations: StrictBool
class TerminologyCapabilitiesTranslation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    needsMap: StrictBool
class TerminologyCapabilitiesClosure(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    translation: StrictBool | None = None
class TerminologyCapabilities(DomainResourceModel):
    resourceType: Literal['TerminologyCapabilities']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    kind: Literal['capability', 'instance', 'requirements']
    software: TerminologyCapabilitiesSoftware | None = None
    implementation: TerminologyCapabilitiesImplementation | None = None
    lockedDate: StrictBool | None = None
    codeSystem: Annotated[list[TerminologyCapabilitiesCodeSystem], Field(min_length=1)] | None = None
    expansion: TerminologyCapabilitiesExpansion | None = None
    codeSearch: Literal['in-compose', 'in-compose-or-expansion', 'in-expansion'] | None = None
    validateCode: TerminologyCapabilitiesValidateCode | None = None
    translation: TerminologyCapabilitiesTranslation | None = None
    closure: TerminologyCapabilitiesClosure | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'TerminologyCapabilities':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class TestPlanDependency(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    predecessor: fhir_types.Reference | None = None
class TestPlanTestCaseDependency(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    predecessor: fhir_types.Reference | None = None
class TestPlanTestCaseTestRunScript(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    language: fhir_types.CodeableConcept | None = None
    sourceString: FHIRString | None = None
    sourceReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'TestPlanTestCaseTestRunScript':
        _present = sum(1 for _f in ('sourceString', 'sourceReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('source[x] allows at most one value')
        return self
class TestPlanTestCaseTestRun(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    narrative: StrictStr | None = None
    script: TestPlanTestCaseTestRunScript | None = None
class TestPlanTestCaseTestData(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.Coding
    content: fhir_types.Reference | None = None
    sourceString: FHIRString | None = None
    sourceReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'TestPlanTestCaseTestData':
        _present = sum(1 for _f in ('sourceString', 'sourceReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('source[x] allows at most one value')
        return self
class TestPlanTestCaseAssertion(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    object: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    result: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
class TestPlanTestCase(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRInteger | None = None
    scope: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    dependency: Annotated[list[TestPlanTestCaseDependency], Field(min_length=1)] | None = None
    testRun: Annotated[list[TestPlanTestCaseTestRun], Field(min_length=1)] | None = None
    testData: Annotated[list[TestPlanTestCaseTestData], Field(min_length=1)] | None = None
    assertion: Annotated[list[TestPlanTestCaseAssertion], Field(min_length=1)] | None = None
class TestPlan(DomainResourceModel):
    resourceType: Literal['TestPlan']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    scope: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    testTools: StrictStr | None = None
    dependency: Annotated[list[TestPlanDependency], Field(min_length=1)] | None = None
    exitCriteria: StrictStr | None = None
    testCase: Annotated[list[TestPlanTestCase], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'TestPlan':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class TestReportParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['client', 'server', 'test-engine']
    uri: StrictStr
    display: FHIRString | None = None
class TestReportSetupActionOperation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    result: Literal['error', 'fail', 'pass', 'skip', 'warning']
    message: StrictStr | None = None
    detail: StrictStr | None = None
class TestReportSetupActionAssertRequirement(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkUri: StrictStr | None = None
    linkCanonical: StrictStr | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'TestReportSetupActionAssertRequirement':
        _present = sum(1 for _f in ('linkUri', 'linkCanonical',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('link[x] allows at most one value')
        return self
class TestReportSetupActionAssert(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    result: Literal['error', 'fail', 'pass', 'skip', 'warning']
    message: StrictStr | None = None
    detail: FHIRString | None = None
    requirement: Annotated[list[TestReportSetupActionAssertRequirement], Field(min_length=1)] | None = None
class TestReportSetupAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    operation: TestReportSetupActionOperation | None = None
    assert_: TestReportSetupActionAssert | None = Field(default=None, alias='assert')
class TestReportSetup(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    action: Annotated[list[TestReportSetupAction], Field(min_length=1)]
class TestReportTestAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    operation: TestReportSetupActionOperation | None = None
    assert_: TestReportSetupActionAssert | None = Field(default=None, alias='assert')
class TestReportTest(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    description: FHIRString | None = None
    action: Annotated[list[TestReportTestAction], Field(min_length=1)]
class TestReportTeardownAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    operation: TestReportSetupActionOperation
class TestReportTeardown(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    action: Annotated[list[TestReportTeardownAction], Field(min_length=1)]
class TestReport(DomainResourceModel):
    resourceType: Literal['TestReport']
    identifier: fhir_types.Identifier | None = None
    name: FHIRString | None = None
    status: Literal['completed', 'entered-in-error', 'in-progress', 'stopped', 'waiting']
    testScript: StrictStr
    result: Literal['fail', 'pass', 'pending']
    score: FHIRDecimal | None = None
    tester: FHIRString | None = None
    issued: FHIRDateTime | None = None
    participant: Annotated[list[TestReportParticipant], Field(min_length=1)] | None = None
    setup: TestReportSetup | None = None
    test: Annotated[list[TestReportTest], Field(min_length=1)] | None = None
    teardown: TestReportTeardown | None = None

class TestScriptOrigin(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    index: FHIRInteger
    profile: fhir_types.Coding
    url: StrictStr | None = None
class TestScriptDestination(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    index: FHIRInteger
    profile: fhir_types.Coding
    url: StrictStr | None = None
class TestScriptMetadataLink(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    url: StrictStr
    description: FHIRString | None = None
class TestScriptMetadataCapability(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    required: StrictBool
    validated: StrictBool
    description: FHIRString | None = None
    origin: Annotated[list[FHIRInteger], Field(min_length=1)] | None = None
    destination: FHIRInteger | None = None
    link: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    capabilities: StrictStr
class TestScriptMetadata(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    link: Annotated[list[TestScriptMetadataLink], Field(min_length=1)] | None = None
    capability: Annotated[list[TestScriptMetadataCapability], Field(min_length=1)]
class TestScriptScope(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    artifact: StrictStr
    conformance: fhir_types.CodeableConcept | None = None
    phase: fhir_types.CodeableConcept | None = None
class TestScriptFixture(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    autocreate: StrictBool
    autodelete: StrictBool
    resource: fhir_types.Reference | None = None
class TestScriptVariable(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    defaultValue: FHIRString | None = None
    description: FHIRString | None = None
    expression: FHIRString | None = None
    headerField: FHIRString | None = None
    hint: FHIRString | None = None
    path: FHIRString | None = None
    sourceId: FHIRId | None = None
class TestScriptSetupActionOperationRequestHeader(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    field: FHIRString
    value: FHIRString
class TestScriptSetupActionOperation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.Coding | None = None
    resource: StrictStr | None = None
    label: FHIRString | None = None
    description: FHIRString | None = None
    accept: FHIRCode | None = None
    contentType: FHIRCode | None = None
    destination: FHIRInteger | None = None
    encodeRequestUrl: StrictBool
    method: Literal['delete', 'get', 'head', 'options', 'patch', 'post', 'put'] | None = None
    origin: FHIRInteger | None = None
    params: FHIRString | None = None
    requestHeader: Annotated[list[TestScriptSetupActionOperationRequestHeader], Field(min_length=1)] | None = None
    requestId: FHIRId | None = None
    responseId: FHIRId | None = None
    sourceId: FHIRId | None = None
    targetId: FHIRId | None = None
    url: FHIRString | None = None
class TestScriptSetupActionAssertRequirement(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    linkUri: StrictStr | None = None
    linkCanonical: StrictStr | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'TestScriptSetupActionAssertRequirement':
        _present = sum(1 for _f in ('linkUri', 'linkCanonical',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('link[x] allows at most one value')
        return self
class TestScriptSetupActionAssert(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    label: FHIRString | None = None
    description: FHIRString | None = None
    direction: Literal['request', 'response'] | None = None
    compareToSourceId: FHIRString | None = None
    compareToSourceExpression: FHIRString | None = None
    compareToSourcePath: FHIRString | None = None
    contentType: FHIRCode | None = None
    defaultManualCompletion: Literal['fail', 'pass', 'skip', 'stop'] | None = None
    expression: FHIRString | None = None
    headerField: FHIRString | None = None
    minimumId: FHIRString | None = None
    navigationLinks: StrictBool | None = None
    operator: Literal['contains', 'empty', 'equals', 'eval', 'greaterThan', 'in', 'lessThan', 'manualEval', 'notContains', 'notEmpty', 'notEquals', 'notIn'] | None = None
    path: FHIRString | None = None
    requestMethod: Literal['delete', 'get', 'head', 'options', 'patch', 'post', 'put'] | None = None
    requestURL: FHIRString | None = None
    resource: StrictStr | None = None
    response: Literal['accepted', 'badGateway', 'badRequest', 'conflict', 'contentTooLarge', 'continue', 'created', 'expectationFailed', 'forbidden', 'found', 'gatewayTimeout', 'gone', 'httpVersionNotSupported', 'internalServerError', 'lengthRequired', 'methodNotAllowed', 'misdirectedRequest', 'movedPermanently', 'multipleChoices', 'noContent', 'nonAuthoritativeInformation', 'notAcceptable', 'notFound', 'notImplemented', 'notModified', 'okay', 'partialContent', 'paymentRequired', 'permanentRedirect', 'preconditionFailed', 'proxyAuthenticationRequired', 'rangeNotSatisfiable', 'requestTimeout', 'resetContent', 'seeOther', 'serviceUnavailable', 'switchingProtocols', 'temporaryRedirect', 'unauthorized', 'unprocessableContent', 'unsupportedMediaType', 'upgradeRequired', 'uriTooLong', 'useProxy'] | None = None
    responseCode: FHIRString | None = None
    sourceId: FHIRId | None = None
    stopTestOnFail: StrictBool
    validateProfileId: FHIRId | None = None
    value: FHIRString | None = None
    warningOnly: StrictBool
    requirement: Annotated[list[TestScriptSetupActionAssertRequirement], Field(min_length=1)] | None = None
class TestScriptSetupAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    operation: TestScriptSetupActionOperation | None = None
    assert_: TestScriptSetupActionAssert | None = Field(default=None, alias='assert')
class TestScriptSetup(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    action: Annotated[list[TestScriptSetupAction], Field(min_length=1)]
class TestScriptTestAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    operation: TestScriptSetupActionOperation | None = None
    assert_: TestScriptSetupActionAssert | None = Field(default=None, alias='assert')
class TestScriptTest(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    description: FHIRString | None = None
    action: Annotated[list[TestScriptTestAction], Field(min_length=1)]
class TestScriptTeardownAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    operation: TestScriptSetupActionOperation
class TestScriptTeardown(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    action: Annotated[list[TestScriptTeardownAction], Field(min_length=1)]
class TestScript(DomainResourceModel):
    resourceType: Literal['TestScript']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    origin: Annotated[list[TestScriptOrigin], Field(min_length=1)] | None = None
    destination: Annotated[list[TestScriptDestination], Field(min_length=1)] | None = None
    metadata: TestScriptMetadata | None = None
    scope: Annotated[list[TestScriptScope], Field(min_length=1)] | None = None
    fixture: Annotated[list[TestScriptFixture], Field(min_length=1)] | None = None
    profile: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    variable: Annotated[list[TestScriptVariable], Field(min_length=1)] | None = None
    setup: TestScriptSetup | None = None
    test: Annotated[list[TestScriptTest], Field(min_length=1)] | None = None
    teardown: TestScriptTeardown | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'TestScript':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class TransportRestriction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    repetitions: FHIRPositiveInt | None = None
    period: fhir_types.Period | None = None
    recipient: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class TransportInput(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueBase64Binary: StrictStr | None = None
    valueBoolean: StrictBool | None = None
    valueCanonical: StrictStr | None = None
    valueCode: FHIRCode | None = None
    valueDate: FHIRDate | None = None
    valueDateTime: FHIRDateTime | None = None
    valueDecimal: FHIRDecimal | None = None
    valueId: FHIRId | None = None
    valueInstant: FHIRInstant | None = None
    valueInteger: FHIRInteger | None = None
    valueInteger64: FHIRInteger64 | None = None
    valueMarkdown: StrictStr | None = None
    valueOid: StrictStr | None = None
    valuePositiveInt: FHIRPositiveInt | None = None
    valueString: FHIRString | None = None
    valueTime: FHIRTime | None = None
    valueUnsignedInt: FHIRUnsignedInt | None = None
    valueUri: StrictStr | None = None
    valueUrl: StrictStr | None = None
    valueUuid: StrictStr | None = None
    valueAddress: fhir_types.Address | None = None
    valueAge: fhir_types.Age | None = None
    valueAnnotation: fhir_types.Annotation | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueCodeableReference: fhir_types.CodeableReference | None = None
    valueCoding: fhir_types.Coding | None = None
    valueContactPoint: fhir_types.ContactPoint | None = None
    valueCount: fhir_types.Count | None = None
    valueDistance: fhir_types.Distance | None = None
    valueDuration: fhir_types.Duration | None = None
    valueHumanName: fhir_types.HumanName | None = None
    valueIdentifier: fhir_types.Identifier | None = None
    valueMoney: fhir_types.Money | None = None
    valuePeriod: fhir_types.Period | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    valueRatio: fhir_types.Ratio | None = None
    valueRatioRange: fhir_types.RatioRange | None = None
    valueReference: fhir_types.Reference | None = None
    valueSampledData: fhir_types.SampledData | None = None
    valueSignature: fhir_types.Signature | None = None
    valueTiming: fhir_types.Timing | None = None
    valueContactDetail: fhir_types.ContactDetail | None = None
    valueDataRequirement: fhir_types.DataRequirement | None = None
    valueExpression: fhir_types.Expression | None = None
    valueParameterDefinition: fhir_types.ParameterDefinition | None = None
    valueRelatedArtifact: fhir_types.RelatedArtifact | None = None
    valueTriggerDefinition: fhir_types.TriggerDefinition | None = None
    valueUsageContext: fhir_types.UsageContext | None = None
    valueAvailability: fhir_types.Availability | None = None
    valueExtendedContactDetail: fhir_types.ExtendedContactDetail | None = None
    valueDosage: fhir_types.Dosage | None = None
    valueMeta: fhir_types.Meta | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'TransportInput':
        _present = sum(1 for _f in ('valueBase64Binary', 'valueBoolean', 'valueCanonical', 'valueCode', 'valueDate', 'valueDateTime', 'valueDecimal', 'valueId', 'valueInstant', 'valueInteger', 'valueInteger64', 'valueMarkdown', 'valueOid', 'valuePositiveInt', 'valueString', 'valueTime', 'valueUnsignedInt', 'valueUri', 'valueUrl', 'valueUuid', 'valueAddress', 'valueAge', 'valueAnnotation', 'valueAttachment', 'valueCodeableConcept', 'valueCodeableReference', 'valueCoding', 'valueContactPoint', 'valueCount', 'valueDistance', 'valueDuration', 'valueHumanName', 'valueIdentifier', 'valueMoney', 'valuePeriod', 'valueQuantity', 'valueRange', 'valueRatio', 'valueRatioRange', 'valueReference', 'valueSampledData', 'valueSignature', 'valueTiming', 'valueContactDetail', 'valueDataRequirement', 'valueExpression', 'valueParameterDefinition', 'valueRelatedArtifact', 'valueTriggerDefinition', 'valueUsageContext', 'valueAvailability', 'valueExtendedContactDetail', 'valueDosage', 'valueMeta',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class TransportOutput(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueBase64Binary: StrictStr | None = None
    valueBoolean: StrictBool | None = None
    valueCanonical: StrictStr | None = None
    valueCode: FHIRCode | None = None
    valueDate: FHIRDate | None = None
    valueDateTime: FHIRDateTime | None = None
    valueDecimal: FHIRDecimal | None = None
    valueId: FHIRId | None = None
    valueInstant: FHIRInstant | None = None
    valueInteger: FHIRInteger | None = None
    valueInteger64: FHIRInteger64 | None = None
    valueMarkdown: StrictStr | None = None
    valueOid: StrictStr | None = None
    valuePositiveInt: FHIRPositiveInt | None = None
    valueString: FHIRString | None = None
    valueTime: FHIRTime | None = None
    valueUnsignedInt: FHIRUnsignedInt | None = None
    valueUri: StrictStr | None = None
    valueUrl: StrictStr | None = None
    valueUuid: StrictStr | None = None
    valueAddress: fhir_types.Address | None = None
    valueAge: fhir_types.Age | None = None
    valueAnnotation: fhir_types.Annotation | None = None
    valueAttachment: fhir_types.Attachment | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueCodeableReference: fhir_types.CodeableReference | None = None
    valueCoding: fhir_types.Coding | None = None
    valueContactPoint: fhir_types.ContactPoint | None = None
    valueCount: fhir_types.Count | None = None
    valueDistance: fhir_types.Distance | None = None
    valueDuration: fhir_types.Duration | None = None
    valueHumanName: fhir_types.HumanName | None = None
    valueIdentifier: fhir_types.Identifier | None = None
    valueMoney: fhir_types.Money | None = None
    valuePeriod: fhir_types.Period | None = None
    valueQuantity: fhir_types.Quantity | None = None
    valueRange: fhir_types.Range | None = None
    valueRatio: fhir_types.Ratio | None = None
    valueRatioRange: fhir_types.RatioRange | None = None
    valueReference: fhir_types.Reference | None = None
    valueSampledData: fhir_types.SampledData | None = None
    valueSignature: fhir_types.Signature | None = None
    valueTiming: fhir_types.Timing | None = None
    valueContactDetail: fhir_types.ContactDetail | None = None
    valueDataRequirement: fhir_types.DataRequirement | None = None
    valueExpression: fhir_types.Expression | None = None
    valueParameterDefinition: fhir_types.ParameterDefinition | None = None
    valueRelatedArtifact: fhir_types.RelatedArtifact | None = None
    valueTriggerDefinition: fhir_types.TriggerDefinition | None = None
    valueUsageContext: fhir_types.UsageContext | None = None
    valueAvailability: fhir_types.Availability | None = None
    valueExtendedContactDetail: fhir_types.ExtendedContactDetail | None = None
    valueDosage: fhir_types.Dosage | None = None
    valueMeta: fhir_types.Meta | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'TransportOutput':
        _present = sum(1 for _f in ('valueBase64Binary', 'valueBoolean', 'valueCanonical', 'valueCode', 'valueDate', 'valueDateTime', 'valueDecimal', 'valueId', 'valueInstant', 'valueInteger', 'valueInteger64', 'valueMarkdown', 'valueOid', 'valuePositiveInt', 'valueString', 'valueTime', 'valueUnsignedInt', 'valueUri', 'valueUrl', 'valueUuid', 'valueAddress', 'valueAge', 'valueAnnotation', 'valueAttachment', 'valueCodeableConcept', 'valueCodeableReference', 'valueCoding', 'valueContactPoint', 'valueCount', 'valueDistance', 'valueDuration', 'valueHumanName', 'valueIdentifier', 'valueMoney', 'valuePeriod', 'valueQuantity', 'valueRange', 'valueRatio', 'valueRatioRange', 'valueReference', 'valueSampledData', 'valueSignature', 'valueTiming', 'valueContactDetail', 'valueDataRequirement', 'valueExpression', 'valueParameterDefinition', 'valueRelatedArtifact', 'valueTriggerDefinition', 'valueUsageContext', 'valueAvailability', 'valueExtendedContactDetail', 'valueDosage', 'valueMeta',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class Transport(DomainResourceModel):
    resourceType: Literal['Transport']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: StrictStr | None = None
    instantiatesUri: StrictStr | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    groupIdentifier: fhir_types.Identifier | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['abandoned', 'cancelled', 'completed', 'entered-in-error', 'in-progress', 'planned'] | None = None
    statusReason: fhir_types.CodeableConcept | None = None
    intent: Literal['filler-order', 'instance-order', 'option', 'order', 'original-order', 'plan', 'proposal', 'reflex-order', 'unknown']
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    code: fhir_types.CodeableConcept | None = None
    description: FHIRString | None = None
    focus: fhir_types.Reference | None = None
    for_: fhir_types.Reference | None = Field(default=None, alias='for')
    encounter: fhir_types.Reference | None = None
    completionTime: FHIRDateTime | None = None
    authoredOn: FHIRDateTime | None = None
    lastModified: FHIRDateTime | None = None
    requester: fhir_types.Reference | None = None
    performerType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    owner: fhir_types.Reference | None = None
    location: fhir_types.Reference | None = None
    insurance: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    relevantHistory: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    restriction: TransportRestriction | None = None
    input: Annotated[list[TransportInput], Field(min_length=1)] | None = None
    output: Annotated[list[TransportOutput], Field(min_length=1)] | None = None
    requestedLocation: fhir_types.Reference
    currentLocation: fhir_types.Reference
    reason: fhir_types.CodeableReference | None = None
    history: fhir_types.Reference | None = None

class ValueSetComposeIncludeConceptDesignation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    language: FHIRCode | None = None
    use: fhir_types.Coding | None = None
    additionalUse: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    value: FHIRString
class ValueSetComposeIncludeConcept(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    display: FHIRString | None = None
    designation: Annotated[list[ValueSetComposeIncludeConceptDesignation], Field(min_length=1)] | None = None
class ValueSetComposeIncludeFilter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    property: FHIRCode
    op: Literal['=', 'child-of', 'descendent-leaf', 'descendent-of', 'exists', 'generalizes', 'in', 'is-a', 'is-not-a', 'not-in', 'regex']
    value: FHIRString
class ValueSetComposeInclude(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    system: StrictStr | None = None
    version: FHIRString | None = None
    concept: Annotated[list[ValueSetComposeIncludeConcept], Field(min_length=1)] | None = None
    filter: Annotated[list[ValueSetComposeIncludeFilter], Field(min_length=1)] | None = None
    valueSet: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    copyright: FHIRString | None = None
class ValueSetCompose(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    lockedDate: FHIRDate | None = None
    inactive: StrictBool | None = None
    include: Annotated[list[ValueSetComposeInclude], Field(min_length=1)]
    exclude: Annotated[list[ValueSetComposeInclude], Field(min_length=1)] | None = None
    property: Annotated[list[FHIRString], Field(min_length=1)] | None = None
class ValueSetExpansionParameter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    valueString: FHIRString | None = None
    valueBoolean: StrictBool | None = None
    valueInteger: FHIRInteger | None = None
    valueDecimal: FHIRDecimal | None = None
    valueUri: StrictStr | None = None
    valueCode: FHIRCode | None = None
    valueDateTime: FHIRDateTime | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ValueSetExpansionParameter':
        _present = sum(1 for _f in ('valueString', 'valueBoolean', 'valueInteger', 'valueDecimal', 'valueUri', 'valueCode', 'valueDateTime',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class ValueSetExpansionProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    uri: StrictStr | None = None
class ValueSetExpansionContainsPropertySubProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    valueCode: FHIRCode | None = None
    valueCoding: fhir_types.Coding | None = None
    valueString: FHIRString | None = None
    valueInteger: FHIRInteger | None = None
    valueBoolean: StrictBool | None = None
    valueDateTime: FHIRDateTime | None = None
    valueDecimal: FHIRDecimal | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ValueSetExpansionContainsPropertySubProperty':
        _present = sum(1 for _f in ('valueCode', 'valueCoding', 'valueString', 'valueInteger', 'valueBoolean', 'valueDateTime', 'valueDecimal',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class ValueSetExpansionContainsProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    valueCode: FHIRCode | None = None
    valueCoding: fhir_types.Coding | None = None
    valueString: FHIRString | None = None
    valueInteger: FHIRInteger | None = None
    valueBoolean: StrictBool | None = None
    valueDateTime: FHIRDateTime | None = None
    valueDecimal: FHIRDecimal | None = None
    subProperty: Annotated[list[ValueSetExpansionContainsPropertySubProperty], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ValueSetExpansionContainsProperty':
        _present = sum(1 for _f in ('valueCode', 'valueCoding', 'valueString', 'valueInteger', 'valueBoolean', 'valueDateTime', 'valueDecimal',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class ValueSetExpansionContains(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    system: StrictStr | None = None
    abstract: StrictBool | None = None
    inactive: StrictBool | None = None
    version: FHIRString | None = None
    code: FHIRCode | None = None
    display: FHIRString | None = None
    designation: Annotated[list[ValueSetComposeIncludeConceptDesignation], Field(min_length=1)] | None = None
    property: Annotated[list[ValueSetExpansionContainsProperty], Field(min_length=1)] | None = None
    contains: Annotated[list[ValueSetExpansionContains], Field(min_length=1)] | None = None
class ValueSetExpansion(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: StrictStr | None = None
    next: StrictStr | None = None
    timestamp: FHIRDateTime
    total: FHIRInteger | None = None
    offset: FHIRInteger | None = None
    parameter: Annotated[list[ValueSetExpansionParameter], Field(min_length=1)] | None = None
    property: Annotated[list[ValueSetExpansionProperty], Field(min_length=1)] | None = None
    contains: Annotated[list[ValueSetExpansionContains], Field(min_length=1)] | None = None
class ValueSetScope(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    inclusionCriteria: FHIRString | None = None
    exclusionCriteria: FHIRString | None = None
class ValueSet(DomainResourceModel):
    resourceType: Literal['ValueSet']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    versionAlgorithmString: FHIRString | None = None
    versionAlgorithmCoding: fhir_types.Coding | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    immutable: StrictBool | None = None
    purpose: StrictStr | None = None
    copyright: StrictStr | None = None
    copyrightLabel: FHIRString | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    topic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    compose: ValueSetCompose | None = None
    expansion: ValueSetExpansion | None = None
    scope: ValueSetScope | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ValueSet':
        _present = sum(1 for _f in ('versionAlgorithmString', 'versionAlgorithmCoding',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('versionAlgorithm[x] allows at most one value')
        return self

class VerificationResultPrimarySource(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    who: fhir_types.Reference | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    communicationMethod: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    validationStatus: fhir_types.CodeableConcept | None = None
    validationDate: FHIRDateTime | None = None
    canPushUpdates: fhir_types.CodeableConcept | None = None
    pushTypeAvailable: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class VerificationResultAttestation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    who: fhir_types.Reference | None = None
    onBehalfOf: fhir_types.Reference | None = None
    communicationMethod: fhir_types.CodeableConcept | None = None
    date: FHIRDate | None = None
    sourceIdentityCertificate: FHIRString | None = None
    proxyIdentityCertificate: FHIRString | None = None
    proxySignature: fhir_types.Signature | None = None
    sourceSignature: fhir_types.Signature | None = None
class VerificationResultValidator(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    organization: fhir_types.Reference
    identityCertificate: FHIRString | None = None
    attestationSignature: fhir_types.Signature | None = None
class VerificationResult(DomainResourceModel):
    resourceType: Literal['VerificationResult']
    target: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    targetLocation: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    need: fhir_types.CodeableConcept | None = None
    status: Literal['attested', 'entered-in-error', 'in-process', 'req-revalid', 'reval-fail', 'val-fail', 'validated']
    statusDate: FHIRDateTime | None = None
    validationType: fhir_types.CodeableConcept | None = None
    validationProcess: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    frequency: fhir_types.Timing | None = None
    lastPerformed: FHIRDateTime | None = None
    nextScheduled: FHIRDate | None = None
    failureAction: fhir_types.CodeableConcept | None = None
    primarySource: Annotated[list[VerificationResultPrimarySource], Field(min_length=1)] | None = None
    attestation: VerificationResultAttestation | None = None
    validator: Annotated[list[VerificationResultValidator], Field(min_length=1)] | None = None

class VisionPrescriptionLensSpecificationPrism(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    amount: FHIRDecimal
    base: Literal['down', 'in', 'out', 'up']
class VisionPrescriptionLensSpecification(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    product: fhir_types.CodeableConcept
    eye: Literal['left', 'right']
    sphere: FHIRDecimal | None = None
    cylinder: FHIRDecimal | None = None
    axis: FHIRInteger | None = None
    prism: Annotated[list[VisionPrescriptionLensSpecificationPrism], Field(min_length=1)] | None = None
    add: FHIRDecimal | None = None
    power: FHIRDecimal | None = None
    backCurve: FHIRDecimal | None = None
    diameter: FHIRDecimal | None = None
    duration: fhir_types.SimpleQuantity | None = None
    color: FHIRString | None = None
    brand: FHIRString | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
class VisionPrescription(DomainResourceModel):
    resourceType: Literal['VisionPrescription']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    created: FHIRDateTime
    patient: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    dateWritten: FHIRDateTime
    prescriber: fhir_types.Reference
    lensSpecification: Annotated[list[VisionPrescriptionLensSpecification], Field(min_length=1)]

RESOURCE_MODELS: dict[str, type[FHIRBaseModel]] = {
    'Account': Account,
    'ActivityDefinition': ActivityDefinition,
    'ActorDefinition': ActorDefinition,
    'AdministrableProductDefinition': AdministrableProductDefinition,
    'AdverseEvent': AdverseEvent,
    'AllergyIntolerance': AllergyIntolerance,
    'Appointment': Appointment,
    'AppointmentResponse': AppointmentResponse,
    'ArtifactAssessment': ArtifactAssessment,
    'AuditEvent': AuditEvent,
    'Basic': Basic,
    'Binary': Binary,
    'BiologicallyDerivedProduct': BiologicallyDerivedProduct,
    'BiologicallyDerivedProductDispense': BiologicallyDerivedProductDispense,
    'BodyStructure': BodyStructure,
    'Bundle': Bundle,
    'CapabilityStatement': CapabilityStatement,
    'CarePlan': CarePlan,
    'CareTeam': CareTeam,
    'ChargeItem': ChargeItem,
    'ChargeItemDefinition': ChargeItemDefinition,
    'Citation': Citation,
    'Claim': Claim,
    'ClaimResponse': ClaimResponse,
    'ClinicalImpression': ClinicalImpression,
    'ClinicalUseDefinition': ClinicalUseDefinition,
    'CodeSystem': CodeSystem,
    'Communication': Communication,
    'CommunicationRequest': CommunicationRequest,
    'CompartmentDefinition': CompartmentDefinition,
    'Composition': Composition,
    'ConceptMap': ConceptMap,
    'Condition': Condition,
    'ConditionDefinition': ConditionDefinition,
    'Consent': Consent,
    'Contract': Contract,
    'Coverage': Coverage,
    'CoverageEligibilityRequest': CoverageEligibilityRequest,
    'CoverageEligibilityResponse': CoverageEligibilityResponse,
    'DetectedIssue': DetectedIssue,
    'Device': Device,
    'DeviceAssociation': DeviceAssociation,
    'DeviceDefinition': DeviceDefinition,
    'DeviceDispense': DeviceDispense,
    'DeviceMetric': DeviceMetric,
    'DeviceRequest': DeviceRequest,
    'DeviceUsage': DeviceUsage,
    'DiagnosticReport': DiagnosticReport,
    'DocumentReference': DocumentReference,
    'Encounter': Encounter,
    'EncounterHistory': EncounterHistory,
    'Endpoint': Endpoint,
    'EnrollmentRequest': EnrollmentRequest,
    'EnrollmentResponse': EnrollmentResponse,
    'EpisodeOfCare': EpisodeOfCare,
    'EventDefinition': EventDefinition,
    'Evidence': Evidence,
    'EvidenceReport': EvidenceReport,
    'EvidenceVariable': EvidenceVariable,
    'ExampleScenario': ExampleScenario,
    'ExplanationOfBenefit': ExplanationOfBenefit,
    'FamilyMemberHistory': FamilyMemberHistory,
    'Flag': Flag,
    'FormularyItem': FormularyItem,
    'GenomicStudy': GenomicStudy,
    'Goal': Goal,
    'GraphDefinition': GraphDefinition,
    'Group': Group,
    'GuidanceResponse': GuidanceResponse,
    'HealthcareService': HealthcareService,
    'ImagingSelection': ImagingSelection,
    'ImagingStudy': ImagingStudy,
    'Immunization': Immunization,
    'ImmunizationEvaluation': ImmunizationEvaluation,
    'ImmunizationRecommendation': ImmunizationRecommendation,
    'ImplementationGuide': ImplementationGuide,
    'Ingredient': Ingredient,
    'InsurancePlan': InsurancePlan,
    'InventoryItem': InventoryItem,
    'InventoryReport': InventoryReport,
    'Invoice': Invoice,
    'Library': Library,
    'Linkage': Linkage,
    'List': List,
    'Location': Location,
    'ManufacturedItemDefinition': ManufacturedItemDefinition,
    'Measure': Measure,
    'MeasureReport': MeasureReport,
    'Medication': Medication,
    'MedicationAdministration': MedicationAdministration,
    'MedicationDispense': MedicationDispense,
    'MedicationKnowledge': MedicationKnowledge,
    'MedicationRequest': MedicationRequest,
    'MedicationStatement': MedicationStatement,
    'MedicinalProductDefinition': MedicinalProductDefinition,
    'MessageDefinition': MessageDefinition,
    'MessageHeader': MessageHeader,
    'MolecularSequence': MolecularSequence,
    'NamingSystem': NamingSystem,
    'NutritionIntake': NutritionIntake,
    'NutritionOrder': NutritionOrder,
    'NutritionProduct': NutritionProduct,
    'Observation': Observation,
    'ObservationDefinition': ObservationDefinition,
    'OperationDefinition': OperationDefinition,
    'OperationOutcome': OperationOutcome,
    'Organization': Organization,
    'OrganizationAffiliation': OrganizationAffiliation,
    'PackagedProductDefinition': PackagedProductDefinition,
    'Parameters': Parameters,
    'Patient': Patient,
    'PaymentNotice': PaymentNotice,
    'PaymentReconciliation': PaymentReconciliation,
    'Permission': Permission,
    'Person': Person,
    'PlanDefinition': PlanDefinition,
    'Practitioner': Practitioner,
    'PractitionerRole': PractitionerRole,
    'Procedure': Procedure,
    'Provenance': Provenance,
    'Questionnaire': Questionnaire,
    'QuestionnaireResponse': QuestionnaireResponse,
    'RegulatedAuthorization': RegulatedAuthorization,
    'RelatedPerson': RelatedPerson,
    'RequestOrchestration': RequestOrchestration,
    'Requirements': Requirements,
    'ResearchStudy': ResearchStudy,
    'ResearchSubject': ResearchSubject,
    'RiskAssessment': RiskAssessment,
    'Schedule': Schedule,
    'SearchParameter': SearchParameter,
    'ServiceRequest': ServiceRequest,
    'Slot': Slot,
    'Specimen': Specimen,
    'SpecimenDefinition': SpecimenDefinition,
    'StructureDefinition': StructureDefinition,
    'StructureMap': StructureMap,
    'Subscription': Subscription,
    'SubscriptionStatus': SubscriptionStatus,
    'SubscriptionTopic': SubscriptionTopic,
    'Substance': Substance,
    'SubstanceDefinition': SubstanceDefinition,
    'SubstanceNucleicAcid': SubstanceNucleicAcid,
    'SubstancePolymer': SubstancePolymer,
    'SubstanceProtein': SubstanceProtein,
    'SubstanceReferenceInformation': SubstanceReferenceInformation,
    'SubstanceSourceMaterial': SubstanceSourceMaterial,
    'SupplyDelivery': SupplyDelivery,
    'SupplyRequest': SupplyRequest,
    'Task': Task,
    'TerminologyCapabilities': TerminologyCapabilities,
    'TestPlan': TestPlan,
    'TestReport': TestReport,
    'TestScript': TestScript,
    'Transport': Transport,
    'ValueSet': ValueSet,
    'VerificationResult': VerificationResult,
    'VisionPrescription': VisionPrescription,
}
Account.model_rebuild()
ActivityDefinition.model_rebuild()
ActorDefinition.model_rebuild()
AdministrableProductDefinition.model_rebuild()
AdverseEvent.model_rebuild()
AllergyIntolerance.model_rebuild()
Appointment.model_rebuild()
AppointmentResponse.model_rebuild()
ArtifactAssessment.model_rebuild()
AuditEvent.model_rebuild()
Basic.model_rebuild()
Binary.model_rebuild()
BiologicallyDerivedProduct.model_rebuild()
BiologicallyDerivedProductDispense.model_rebuild()
BodyStructure.model_rebuild()
Bundle.model_rebuild()
CapabilityStatement.model_rebuild()
CarePlan.model_rebuild()
CareTeam.model_rebuild()
ChargeItem.model_rebuild()
ChargeItemDefinition.model_rebuild()
Citation.model_rebuild()
Claim.model_rebuild()
ClaimResponse.model_rebuild()
ClinicalImpression.model_rebuild()
ClinicalUseDefinition.model_rebuild()
CodeSystem.model_rebuild()
Communication.model_rebuild()
CommunicationRequest.model_rebuild()
CompartmentDefinition.model_rebuild()
Composition.model_rebuild()
ConceptMap.model_rebuild()
Condition.model_rebuild()
ConditionDefinition.model_rebuild()
Consent.model_rebuild()
Contract.model_rebuild()
Coverage.model_rebuild()
CoverageEligibilityRequest.model_rebuild()
CoverageEligibilityResponse.model_rebuild()
DetectedIssue.model_rebuild()
Device.model_rebuild()
DeviceAssociation.model_rebuild()
DeviceDefinition.model_rebuild()
DeviceDispense.model_rebuild()
DeviceMetric.model_rebuild()
DeviceRequest.model_rebuild()
DeviceUsage.model_rebuild()
DiagnosticReport.model_rebuild()
DocumentReference.model_rebuild()
Encounter.model_rebuild()
EncounterHistory.model_rebuild()
Endpoint.model_rebuild()
EnrollmentRequest.model_rebuild()
EnrollmentResponse.model_rebuild()
EpisodeOfCare.model_rebuild()
EventDefinition.model_rebuild()
Evidence.model_rebuild()
EvidenceReport.model_rebuild()
EvidenceVariable.model_rebuild()
ExampleScenario.model_rebuild()
ExplanationOfBenefit.model_rebuild()
FamilyMemberHistory.model_rebuild()
Flag.model_rebuild()
FormularyItem.model_rebuild()
GenomicStudy.model_rebuild()
Goal.model_rebuild()
GraphDefinition.model_rebuild()
Group.model_rebuild()
GuidanceResponse.model_rebuild()
HealthcareService.model_rebuild()
ImagingSelection.model_rebuild()
ImagingStudy.model_rebuild()
Immunization.model_rebuild()
ImmunizationEvaluation.model_rebuild()
ImmunizationRecommendation.model_rebuild()
ImplementationGuide.model_rebuild()
Ingredient.model_rebuild()
InsurancePlan.model_rebuild()
InventoryItem.model_rebuild()
InventoryReport.model_rebuild()
Invoice.model_rebuild()
Library.model_rebuild()
Linkage.model_rebuild()
List.model_rebuild()
Location.model_rebuild()
ManufacturedItemDefinition.model_rebuild()
Measure.model_rebuild()
MeasureReport.model_rebuild()
Medication.model_rebuild()
MedicationAdministration.model_rebuild()
MedicationDispense.model_rebuild()
MedicationKnowledge.model_rebuild()
MedicationRequest.model_rebuild()
MedicationStatement.model_rebuild()
MedicinalProductDefinition.model_rebuild()
MessageDefinition.model_rebuild()
MessageHeader.model_rebuild()
MolecularSequence.model_rebuild()
NamingSystem.model_rebuild()
NutritionIntake.model_rebuild()
NutritionOrder.model_rebuild()
NutritionProduct.model_rebuild()
Observation.model_rebuild()
ObservationDefinition.model_rebuild()
OperationDefinition.model_rebuild()
OperationOutcome.model_rebuild()
Organization.model_rebuild()
OrganizationAffiliation.model_rebuild()
PackagedProductDefinition.model_rebuild()
Parameters.model_rebuild()
Patient.model_rebuild()
PaymentNotice.model_rebuild()
PaymentReconciliation.model_rebuild()
Permission.model_rebuild()
Person.model_rebuild()
PlanDefinition.model_rebuild()
Practitioner.model_rebuild()
PractitionerRole.model_rebuild()
Procedure.model_rebuild()
Provenance.model_rebuild()
Questionnaire.model_rebuild()
QuestionnaireResponse.model_rebuild()
RegulatedAuthorization.model_rebuild()
RelatedPerson.model_rebuild()
RequestOrchestration.model_rebuild()
Requirements.model_rebuild()
ResearchStudy.model_rebuild()
ResearchSubject.model_rebuild()
RiskAssessment.model_rebuild()
Schedule.model_rebuild()
SearchParameter.model_rebuild()
ServiceRequest.model_rebuild()
Slot.model_rebuild()
Specimen.model_rebuild()
SpecimenDefinition.model_rebuild()
StructureDefinition.model_rebuild()
StructureMap.model_rebuild()
Subscription.model_rebuild()
SubscriptionStatus.model_rebuild()
SubscriptionTopic.model_rebuild()
Substance.model_rebuild()
SubstanceDefinition.model_rebuild()
SubstanceNucleicAcid.model_rebuild()
SubstancePolymer.model_rebuild()
SubstanceProtein.model_rebuild()
SubstanceReferenceInformation.model_rebuild()
SubstanceSourceMaterial.model_rebuild()
SupplyDelivery.model_rebuild()
SupplyRequest.model_rebuild()
Task.model_rebuild()
TerminologyCapabilities.model_rebuild()
TestPlan.model_rebuild()
TestReport.model_rebuild()
TestScript.model_rebuild()
Transport.model_rebuild()
ValueSet.model_rebuild()
VerificationResult.model_rebuild()
VisionPrescription.model_rebuild()
