"""Generated FHIR R4B resource models (141 base resources)."""
from __future__ import annotations
from typing import Annotated, Any, Literal
from pydantic import Field, StrictBool, StrictStr, model_validator
from fhirlance.r4b import types as fhir_types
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
class Account(DomainResourceModel):
    resourceType: Literal['Account']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'entered-in-error', 'inactive', 'on-hold', 'unknown']
    type: fhir_types.CodeableConcept | None = None
    name: FHIRString | None = None
    subject: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    servicePeriod: fhir_types.Period | None = None
    coverage: Annotated[list[AccountCoverage], Field(min_length=1)] | None = None
    owner: fhir_types.Reference | None = None
    description: FHIRString | None = None
    guarantor: Annotated[list[AccountGuarantor], Field(min_length=1)] | None = None
    partOf: fhir_types.Reference | None = None

class ActivityDefinitionParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['device', 'patient', 'practitioner', 'related-person']
    role: fhir_types.CodeableConcept | None = None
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
    usage: FHIRString | None = None
    copyright: StrictStr | None = None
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
    kind: Literal['Appointment', 'AppointmentResponse', 'CarePlan', 'Claim', 'CommunicationRequest', 'Contract', 'DeviceRequest', 'EnrollmentRequest', 'ImmunizationRecommendation', 'MedicationRequest', 'NutritionOrder', 'ServiceRequest', 'SupplyRequest', 'Task', 'VisionPrescription'] | None = None
    profile: StrictStr | None = None
    code: fhir_types.CodeableConcept | None = None
    intent: Literal['directive', 'filler-order', 'instance-order', 'option', 'order', 'original-order', 'plan', 'proposal', 'reflex-order'] | None = None
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    doNotPerform: StrictBool | None = None
    timingTiming: fhir_types.Timing | None = None
    timingDateTime: FHIRDateTime | None = None
    timingAge: fhir_types.Age | None = None
    timingPeriod: fhir_types.Period | None = None
    timingRange: fhir_types.Range | None = None
    timingDuration: fhir_types.Duration | None = None
    location: fhir_types.Reference | None = None
    participant: Annotated[list[ActivityDefinitionParticipant], Field(min_length=1)] | None = None
    productReference: fhir_types.Reference | None = None
    productCodeableConcept: fhir_types.CodeableConcept | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    dosage: Annotated[list[fhir_types.Dosage], Field(min_length=1)] | None = None
    bodySite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    specimenRequirement: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    observationRequirement: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    observationResultRequirement: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    transform: StrictStr | None = None
    dynamicValue: Annotated[list[ActivityDefinitionDynamicValue], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ActivityDefinition':
        _present = sum(1 for _f in ('subjectCodeableConcept', 'subjectReference', 'subjectCanonical',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('subject[x] allows at most one value')
        _present = sum(1 for _f in ('timingTiming', 'timingDateTime', 'timingAge', 'timingPeriod', 'timingRange', 'timingDuration',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('timing[x] allows at most one value')
        _present = sum(1 for _f in ('productReference', 'productCodeableConcept',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('product[x] allows at most one value')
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
    valueAttachment: fhir_types.Attachment | None = None
    status: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'AdministrableProductDefinitionProperty':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueQuantity', 'valueDate', 'valueBoolean', 'valueAttachment',) if getattr(self, _f) is not None)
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
    property: Annotated[list[AdministrableProductDefinitionProperty], Field(min_length=1)] | None = None
    routeOfAdministration: Annotated[list[AdministrableProductDefinitionRouteOfAdministration], Field(min_length=1)]

class AdverseEventSuspectEntityCausality(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    assessment: fhir_types.CodeableConcept | None = None
    productRelatedness: FHIRString | None = None
    author: fhir_types.Reference | None = None
    method: fhir_types.CodeableConcept | None = None
class AdverseEventSuspectEntity(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    instance: fhir_types.Reference
    causality: Annotated[list[AdverseEventSuspectEntityCausality], Field(min_length=1)] | None = None
class AdverseEvent(DomainResourceModel):
    resourceType: Literal['AdverseEvent']
    identifier: fhir_types.Identifier | None = None
    actuality: Literal['actual', 'potential']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    event: fhir_types.CodeableConcept | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    date: FHIRDateTime | None = None
    detected: FHIRDateTime | None = None
    recordedDate: FHIRDateTime | None = None
    resultingCondition: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    seriousness: fhir_types.CodeableConcept | None = None
    severity: fhir_types.CodeableConcept | None = None
    outcome: fhir_types.CodeableConcept | None = None
    recorder: fhir_types.Reference | None = None
    contributor: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    suspectEntity: Annotated[list[AdverseEventSuspectEntity], Field(min_length=1)] | None = None
    subjectMedicalHistory: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    referenceDocument: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    study: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class AllergyIntoleranceReaction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    substance: fhir_types.CodeableConcept | None = None
    manifestation: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)]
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
    type: Literal['allergy', 'intolerance'] | None = None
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
    recorder: fhir_types.Reference | None = None
    asserter: fhir_types.Reference | None = None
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
    actor: fhir_types.Reference | None = None
    required: Literal['information-only', 'optional', 'required'] | None = None
    status: Literal['accepted', 'declined', 'needs-action', 'tentative']
    period: fhir_types.Period | None = None
class Appointment(DomainResourceModel):
    resourceType: Literal['Appointment']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['arrived', 'booked', 'cancelled', 'checked-in', 'entered-in-error', 'fulfilled', 'noshow', 'pending', 'proposed', 'waitlist']
    cancelationReason: fhir_types.CodeableConcept | None = None
    serviceCategory: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    serviceType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    specialty: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    appointmentType: fhir_types.CodeableConcept | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    priority: FHIRUnsignedInt | None = None
    description: FHIRString | None = None
    supportingInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    start: FHIRInstant | None = None
    end: FHIRInstant | None = None
    minutesDuration: FHIRPositiveInt | None = None
    slot: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    created: FHIRDateTime | None = None
    comment: FHIRString | None = None
    patientInstruction: FHIRString | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    participant: Annotated[list[AppointmentParticipant], Field(min_length=1)]
    requestedPeriod: Annotated[list[fhir_types.Period], Field(min_length=1)] | None = None

class AppointmentResponse(DomainResourceModel):
    resourceType: Literal['AppointmentResponse']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    appointment: fhir_types.Reference
    start: FHIRInstant | None = None
    end: FHIRInstant | None = None
    participantType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    actor: fhir_types.Reference | None = None
    participantStatus: Literal['accepted', 'declined', 'needs-action', 'tentative']
    comment: FHIRString | None = None

class AuditEventAgentNetwork(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    address: FHIRString | None = None
    type: Literal['1', '2', '3', '4', '5'] | None = None
class AuditEventAgent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    role: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    who: fhir_types.Reference | None = None
    altId: FHIRString | None = None
    name: FHIRString | None = None
    requestor: StrictBool
    location: fhir_types.Reference | None = None
    policy: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    media: fhir_types.Coding | None = None
    network: AuditEventAgentNetwork | None = None
    purposeOfUse: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class AuditEventSource(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    site: FHIRString | None = None
    observer: fhir_types.Reference
    type: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
class AuditEventEntityDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: FHIRString
    valueString: FHIRString | None = None
    valueBase64Binary: StrictStr | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'AuditEventEntityDetail':
        _present = sum(1 for _f in ('valueString', 'valueBase64Binary',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class AuditEventEntity(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    what: fhir_types.Reference | None = None
    type: fhir_types.Coding | None = None
    role: fhir_types.Coding | None = None
    lifecycle: fhir_types.Coding | None = None
    securityLabel: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    description: FHIRString | None = None
    query: StrictStr | None = None
    detail: Annotated[list[AuditEventEntityDetail], Field(min_length=1)] | None = None
class AuditEvent(DomainResourceModel):
    resourceType: Literal['AuditEvent']
    type: fhir_types.Coding
    subtype: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    action: Literal['C', 'D', 'E', 'R', 'U'] | None = None
    period: fhir_types.Period | None = None
    recorded: FHIRInstant
    outcome: Literal['0', '12', '4', '8'] | None = None
    outcomeDesc: FHIRString | None = None
    purposeOfEvent: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    agent: Annotated[list[AuditEventAgent], Field(min_length=1)]
    source: AuditEventSource
    entity: Annotated[list[AuditEventEntity], Field(min_length=1)] | None = None

class Basic(DomainResourceModel):
    resourceType: Literal['Basic']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    subject: fhir_types.Reference | None = None
    created: FHIRDate | None = None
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
class BiologicallyDerivedProductProcessing(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    procedure: fhir_types.CodeableConcept | None = None
    additive: fhir_types.Reference | None = None
    timeDateTime: FHIRDateTime | None = None
    timePeriod: fhir_types.Period | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'BiologicallyDerivedProductProcessing':
        _present = sum(1 for _f in ('timeDateTime', 'timePeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('time[x] allows at most one value')
        return self
class BiologicallyDerivedProductManipulation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    timeDateTime: FHIRDateTime | None = None
    timePeriod: fhir_types.Period | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'BiologicallyDerivedProductManipulation':
        _present = sum(1 for _f in ('timeDateTime', 'timePeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('time[x] allows at most one value')
        return self
class BiologicallyDerivedProductStorage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    temperature: FHIRDecimal | None = None
    scale: Literal['celsius', 'farenheit', 'kelvin'] | None = None
    duration: fhir_types.Period | None = None
class BiologicallyDerivedProduct(DomainResourceModel):
    resourceType: Literal['BiologicallyDerivedProduct']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    productCategory: Literal['biologicalAgent', 'cells', 'fluid', 'organ', 'tissue'] | None = None
    productCode: fhir_types.CodeableConcept | None = None
    status: Literal['available', 'unavailable'] | None = None
    request: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    quantity: FHIRInteger | None = None
    parent: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    collection: BiologicallyDerivedProductCollection | None = None
    processing: Annotated[list[BiologicallyDerivedProductProcessing], Field(min_length=1)] | None = None
    manipulation: BiologicallyDerivedProductManipulation | None = None
    storage: Annotated[list[BiologicallyDerivedProductStorage], Field(min_length=1)] | None = None

class BodyStructure(DomainResourceModel):
    resourceType: Literal['BodyStructure']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    morphology: fhir_types.CodeableConcept | None = None
    location: fhir_types.CodeableConcept | None = None
    locationQualifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    image: Annotated[list[fhir_types.Attachment], Field(min_length=1)] | None = None
    patient: fhir_types.Reference

class BundleLink(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    relation: FHIRString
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
    type: Literal['batch', 'batch-response', 'collection', 'document', 'history', 'message', 'searchset', 'transaction', 'transaction-response']
    timestamp: FHIRInstant | None = None
    total: FHIRUnsignedInt | None = None
    link: Annotated[list[BundleLink], Field(min_length=1)] | None = None
    entry: Annotated[list[BundleEntry], Field(min_length=1)] | None = None
    signature: fhir_types.Signature | None = None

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
    description: FHIRString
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
    version: FHIRString | None = None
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
    kind: Literal['capability', 'instance', 'requirements']
    instantiates: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    imports: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    software: CapabilityStatementSoftware | None = None
    implementation: CapabilityStatementImplementation | None = None
    fhirVersion: Literal['0.0.80', '0.0.81', '0.0.82', '0.01', '0.05', '0.06', '0.11', '0.4.0', '0.5.0', '1.0.0', '1.0.1', '1.0.2', '1.1.0', '1.4.0', '1.6.0', '1.8.0', '3.0.0', '3.0.1', '3.0.2', '3.3.0', '3.5.0', '4.0.0', '4.0.1', '4.1.0', '4.3.0', '4.3.0-cibuild', '4.3.0-snapshot1']
    format: Annotated[list[FHIRCode], Field(min_length=1)]
    patchFormat: Annotated[list[FHIRCode], Field(min_length=1)] | None = None
    implementationGuide: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    rest: Annotated[list[CapabilityStatementRest], Field(min_length=1)] | None = None
    messaging: Annotated[list[CapabilityStatementMessaging], Field(min_length=1)] | None = None
    document: Annotated[list[CapabilityStatementDocument], Field(min_length=1)] | None = None

class CarePlanActivityDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    kind: Literal['Appointment', 'CommunicationRequest', 'DeviceRequest', 'MedicationRequest', 'NutritionOrder', 'ServiceRequest', 'Task', 'VisionPrescription'] | None = None
    instantiatesCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiatesUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    goal: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['cancelled', 'completed', 'entered-in-error', 'in-progress', 'not-started', 'on-hold', 'scheduled', 'stopped', 'unknown']
    statusReason: fhir_types.CodeableConcept | None = None
    doNotPerform: StrictBool | None = None
    scheduledTiming: fhir_types.Timing | None = None
    scheduledPeriod: fhir_types.Period | None = None
    scheduledString: FHIRString | None = None
    location: fhir_types.Reference | None = None
    performer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    productCodeableConcept: fhir_types.CodeableConcept | None = None
    productReference: fhir_types.Reference | None = None
    dailyAmount: fhir_types.SimpleQuantity | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    description: FHIRString | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CarePlanActivityDetail':
        _present = sum(1 for _f in ('scheduledTiming', 'scheduledPeriod', 'scheduledString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('scheduled[x] allows at most one value')
        _present = sum(1 for _f in ('productCodeableConcept', 'productReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('product[x] allows at most one value')
        return self
class CarePlanActivity(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    outcomeCodeableConcept: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    outcomeReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    progress: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    reference: fhir_types.Reference | None = None
    detail: CarePlanActivityDetail | None = None
class CarePlan(DomainResourceModel):
    resourceType: Literal['CarePlan']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiatesUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    replaces: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['active', 'completed', 'draft', 'entered-in-error', 'on-hold', 'revoked', 'unknown']
    intent: Literal['option', 'order', 'plan', 'proposal']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    title: FHIRString | None = None
    description: FHIRString | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    period: fhir_types.Period | None = None
    created: FHIRDateTime | None = None
    author: fhir_types.Reference | None = None
    contributor: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    careTeam: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    addresses: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    goal: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    activity: Annotated[list[CarePlanActivity], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

class CareTeamParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    role: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    member: fhir_types.Reference | None = None
    onBehalfOf: fhir_types.Reference | None = None
    period: fhir_types.Period | None = None
class CareTeam(DomainResourceModel):
    resourceType: Literal['CareTeam']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'entered-in-error', 'inactive', 'proposed', 'suspended'] | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    subject: fhir_types.Reference | None = None
    encounter: fhir_types.Reference | None = None
    period: fhir_types.Period | None = None
    participant: Annotated[list[CareTeamParticipant], Field(min_length=1)] | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    managingOrganization: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

class CatalogEntryRelatedEntry(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    relationtype: Literal['is-replaced-by', 'triggers']
    item: fhir_types.Reference
class CatalogEntry(DomainResourceModel):
    resourceType: Literal['CatalogEntry']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    orderable: StrictBool
    referencedItem: fhir_types.Reference
    additionalIdentifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    classification: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    status: Literal['active', 'draft', 'retired', 'unknown'] | None = None
    validityPeriod: fhir_types.Period | None = None
    validTo: FHIRDateTime | None = None
    lastUpdated: FHIRDateTime | None = None
    additionalCharacteristic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    additionalClassification: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    relatedEntry: Annotated[list[CatalogEntryRelatedEntry], Field(min_length=1)] | None = None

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
    context: fhir_types.Reference | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrencePeriod: fhir_types.Period | None = None
    occurrenceTiming: fhir_types.Timing | None = None
    performer: Annotated[list[ChargeItemPerformer], Field(min_length=1)] | None = None
    performingOrganization: fhir_types.Reference | None = None
    requestingOrganization: fhir_types.Reference | None = None
    costCenter: fhir_types.Reference | None = None
    quantity: fhir_types.Quantity | None = None
    bodysite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    factorOverride: FHIRDecimal | None = None
    priceOverride: fhir_types.Money | None = None
    overrideReason: FHIRString | None = None
    enterer: fhir_types.Reference | None = None
    enteredDate: FHIRDateTime | None = None
    reason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    service: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    productReference: fhir_types.Reference | None = None
    productCodeableConcept: fhir_types.CodeableConcept | None = None
    account: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    supportingInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ChargeItem':
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrencePeriod', 'occurrenceTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurrence[x] allows at most one value')
        _present = sum(1 for _f in ('productReference', 'productCodeableConcept',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('product[x] allows at most one value')
        return self

class ChargeItemDefinitionApplicability(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    language: FHIRString | None = None
    expression: FHIRString | None = None
class ChargeItemDefinitionPropertyGroupPriceComponent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['base', 'deduction', 'discount', 'informational', 'surcharge', 'tax']
    code: fhir_types.CodeableConcept | None = None
    factor: FHIRDecimal | None = None
    amount: fhir_types.Money | None = None
class ChargeItemDefinitionPropertyGroup(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    applicability: Annotated[list[ChargeItemDefinitionApplicability], Field(min_length=1)] | None = None
    priceComponent: Annotated[list[ChargeItemDefinitionPropertyGroupPriceComponent], Field(min_length=1)] | None = None
class ChargeItemDefinition(DomainResourceModel):
    resourceType: Literal['ChargeItemDefinition']
    url: StrictStr
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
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
    copyright: StrictStr | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    code: fhir_types.CodeableConcept | None = None
    instance: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    applicability: Annotated[list[ChargeItemDefinitionApplicability], Field(min_length=1)] | None = None
    propertyGroup: Annotated[list[ChargeItemDefinitionPropertyGroup], Field(min_length=1)] | None = None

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
class CitationRelatesTo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    relationshipType: fhir_types.CodeableConcept
    targetClassifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    targetUri: StrictStr | None = None
    targetIdentifier: fhir_types.Identifier | None = None
    targetReference: fhir_types.Reference | None = None
    targetAttachment: fhir_types.Attachment | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CitationRelatesTo':
        _present = sum(1 for _f in ('targetUri', 'targetIdentifier', 'targetReference', 'targetAttachment',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('target[x] requires exactly one value')
        return self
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
    relationshipType: fhir_types.CodeableConcept
    targetClassifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    targetUri: StrictStr | None = None
    targetIdentifier: fhir_types.Identifier | None = None
    targetReference: fhir_types.Reference | None = None
    targetAttachment: fhir_types.Attachment | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CitationCitedArtifactRelatesTo':
        _present = sum(1 for _f in ('targetUri', 'targetIdentifier', 'targetReference', 'targetAttachment',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('target[x] requires exactly one value')
        return self
class CitationCitedArtifactPublicationFormPublishedIn(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    title: FHIRString | None = None
    publisher: fhir_types.Reference | None = None
    publisherLocation: FHIRString | None = None
class CitationCitedArtifactPublicationFormPeriodicReleaseDateOfPublication(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    date: FHIRDate | None = None
    year: FHIRString | None = None
    month: FHIRString | None = None
    day: FHIRString | None = None
    season: FHIRString | None = None
    text: FHIRString | None = None
class CitationCitedArtifactPublicationFormPeriodicRelease(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    citedMedium: fhir_types.CodeableConcept | None = None
    volume: FHIRString | None = None
    issue: FHIRString | None = None
    dateOfPublication: CitationCitedArtifactPublicationFormPeriodicReleaseDateOfPublication | None = None
class CitationCitedArtifactPublicationForm(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    publishedIn: CitationCitedArtifactPublicationFormPublishedIn | None = None
    periodicRelease: CitationCitedArtifactPublicationFormPeriodicRelease | None = None
    articleDate: FHIRDateTime | None = None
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
    type: fhir_types.CodeableConcept | None = None
    url: StrictStr | None = None
class CitationCitedArtifactClassificationWhoClassified(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    person: fhir_types.Reference | None = None
    organization: fhir_types.Reference | None = None
    publisher: fhir_types.Reference | None = None
    classifierCopyright: FHIRString | None = None
    freeToShare: StrictBool | None = None
class CitationCitedArtifactClassification(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    classifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    whoClassified: CitationCitedArtifactClassificationWhoClassified | None = None
class CitationCitedArtifactContributorshipEntryAffiliationInfo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    affiliation: FHIRString | None = None
    role: FHIRString | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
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
    name: fhir_types.HumanName | None = None
    initials: FHIRString | None = None
    collectiveName: FHIRString | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    affiliationInfo: Annotated[list[CitationCitedArtifactContributorshipEntryAffiliationInfo], Field(min_length=1)] | None = None
    address: Annotated[list[fhir_types.Address], Field(min_length=1)] | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    contributionType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    role: fhir_types.CodeableConcept | None = None
    contributionInstance: Annotated[list[CitationCitedArtifactContributorshipEntryContributionInstance], Field(min_length=1)] | None = None
    correspondingContact: StrictBool | None = None
    listOrder: FHIRPositiveInt | None = None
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
    relatesTo: Annotated[list[CitationRelatesTo], Field(min_length=1)] | None = None
    citedArtifact: CitationCitedArtifact | None = None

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
class ClaimCareTeam(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    provider: fhir_types.Reference
    responsible: StrictBool | None = None
    role: fhir_types.CodeableConcept | None = None
    qualification: fhir_types.CodeableConcept | None = None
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
    reason: fhir_types.CodeableConcept | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ClaimSupportingInfo':
        _present = sum(1 for _f in ('timingDate', 'timingPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('timing[x] allows at most one value')
        _present = sum(1 for _f in ('valueBoolean', 'valueString', 'valueQuantity', 'valueAttachment', 'valueReference',) if getattr(self, _f) is not None)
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
    packageCode: fhir_types.CodeableConcept | None = None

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
class ClaimItemDetailSubDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    revenue: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    programCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    net: fhir_types.Money | None = None
    udi: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class ClaimItemDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    revenue: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    programCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    net: fhir_types.Money | None = None
    udi: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    subDetail: Annotated[list[ClaimItemDetailSubDetail], Field(min_length=1)] | None = None
class ClaimItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    careTeamSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    diagnosisSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    procedureSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    informationSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    revenue: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept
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
    net: fhir_types.Money | None = None
    udi: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    bodySite: fhir_types.CodeableConcept | None = None
    subSite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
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
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    type: fhir_types.CodeableConcept
    subType: fhir_types.CodeableConcept | None = None
    use: Literal['claim', 'preauthorization', 'predetermination']
    patient: fhir_types.Reference
    billablePeriod: fhir_types.Period | None = None
    created: FHIRDateTime
    enterer: fhir_types.Reference | None = None
    insurer: fhir_types.Reference | None = None
    provider: fhir_types.Reference
    priority: fhir_types.CodeableConcept
    fundsReserve: fhir_types.CodeableConcept | None = None
    related: Annotated[list[ClaimRelated], Field(min_length=1)] | None = None
    prescription: fhir_types.Reference | None = None
    originalPrescription: fhir_types.Reference | None = None
    payee: ClaimPayee | None = None
    referral: fhir_types.Reference | None = None
    facility: fhir_types.Reference | None = None
    careTeam: Annotated[list[ClaimCareTeam], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[ClaimSupportingInfo], Field(min_length=1)] | None = None
    diagnosis: Annotated[list[ClaimDiagnosis], Field(min_length=1)] | None = None
    procedure: Annotated[list[ClaimProcedure], Field(min_length=1)] | None = None
    insurance: Annotated[list[ClaimInsurance], Field(min_length=1)]
    accident: ClaimAccident | None = None
    item: Annotated[list[ClaimItem], Field(min_length=1)] | None = None
    total: fhir_types.Money | None = None

class ClaimResponseItemAdjudication(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept
    reason: fhir_types.CodeableConcept | None = None
    amount: fhir_types.Money | None = None
    value: FHIRDecimal | None = None
class ClaimResponseItemDetailSubDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    subDetailSequence: FHIRPositiveInt
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    adjudication: Annotated[list[ClaimResponseItemAdjudication], Field(min_length=1)] | None = None
class ClaimResponseItemDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    detailSequence: FHIRPositiveInt
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    adjudication: Annotated[list[ClaimResponseItemAdjudication], Field(min_length=1)]
    subDetail: Annotated[list[ClaimResponseItemDetailSubDetail], Field(min_length=1)] | None = None
class ClaimResponseItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemSequence: FHIRPositiveInt
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    adjudication: Annotated[list[ClaimResponseItemAdjudication], Field(min_length=1)]
    detail: Annotated[list[ClaimResponseItemDetail], Field(min_length=1)] | None = None
class ClaimResponseAddItemDetailSubDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    productOrService: fhir_types.CodeableConcept
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    net: fhir_types.Money | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    adjudication: Annotated[list[ClaimResponseItemAdjudication], Field(min_length=1)]
class ClaimResponseAddItemDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    productOrService: fhir_types.CodeableConcept
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    net: fhir_types.Money | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    adjudication: Annotated[list[ClaimResponseItemAdjudication], Field(min_length=1)]
    subDetail: Annotated[list[ClaimResponseAddItemDetailSubDetail], Field(min_length=1)] | None = None
class ClaimResponseAddItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    detailSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    subdetailSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    provider: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    productOrService: fhir_types.CodeableConcept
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
    net: fhir_types.Money | None = None
    bodySite: fhir_types.CodeableConcept | None = None
    subSite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    adjudication: Annotated[list[ClaimResponseItemAdjudication], Field(min_length=1)]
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
    type: Literal['display', 'print', 'printoper'] | None = None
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
class ClaimResponse(DomainResourceModel):
    resourceType: Literal['ClaimResponse']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    type: fhir_types.CodeableConcept
    subType: fhir_types.CodeableConcept | None = None
    use: Literal['claim', 'preauthorization', 'predetermination']
    patient: fhir_types.Reference
    created: FHIRDateTime
    insurer: fhir_types.Reference
    requestor: fhir_types.Reference | None = None
    request: fhir_types.Reference | None = None
    outcome: Literal['complete', 'error', 'partial', 'queued']
    disposition: FHIRString | None = None
    preAuthRef: FHIRString | None = None
    preAuthPeriod: fhir_types.Period | None = None
    payeeType: fhir_types.CodeableConcept | None = None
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

class ClinicalImpressionInvestigation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    item: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class ClinicalImpressionFinding(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemCodeableConcept: fhir_types.CodeableConcept | None = None
    itemReference: fhir_types.Reference | None = None
    basis: FHIRString | None = None
class ClinicalImpression(DomainResourceModel):
    resourceType: Literal['ClinicalImpression']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['completed', 'entered-in-error', 'in-progress']
    statusReason: fhir_types.CodeableConcept | None = None
    code: fhir_types.CodeableConcept | None = None
    description: FHIRString | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    effectiveDateTime: FHIRDateTime | None = None
    effectivePeriod: fhir_types.Period | None = None
    date: FHIRDateTime | None = None
    assessor: fhir_types.Reference | None = None
    previous: fhir_types.Reference | None = None
    problem: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    investigation: Annotated[list[ClinicalImpressionInvestigation], Field(min_length=1)] | None = None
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
    therapy: fhir_types.CodeableReference
class ClinicalUseDefinitionContraindication(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    diseaseSymptomProcedure: fhir_types.CodeableReference | None = None
    diseaseStatus: fhir_types.CodeableReference | None = None
    comorbidity: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    indication: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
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
    undesirableEffect: ClinicalUseDefinitionUndesirableEffect | None = None
    warning: ClinicalUseDefinitionWarning | None = None

class CodeSystemFilter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode
    description: FHIRString | None = None
    operator: Annotated[list[Literal['=', 'descendent-of', 'exists', 'generalizes', 'in', 'is-a', 'is-not-a', 'not-in', 'regex']], Field(min_length=1)]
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

class CommunicationPayload(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    contentString: FHIRString | None = None
    contentAttachment: fhir_types.Attachment | None = None
    contentReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CommunicationPayload':
        _present = sum(1 for _f in ('contentString', 'contentAttachment', 'contentReference',) if getattr(self, _f) is not None)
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
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    payload: Annotated[list[CommunicationPayload], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

class CommunicationRequestPayload(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    contentString: FHIRString | None = None
    contentAttachment: fhir_types.Attachment | None = None
    contentReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CommunicationRequestPayload':
        _present = sum(1 for _f in ('contentString', 'contentAttachment', 'contentReference',) if getattr(self, _f) is not None)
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
    sender: fhir_types.Reference | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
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
class CompartmentDefinition(DomainResourceModel):
    resourceType: Literal['CompartmentDefinition']
    url: StrictStr
    version: FHIRString | None = None
    name: FHIRString
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    code: Literal['Device', 'Encounter', 'Patient', 'Practitioner', 'RelatedPerson']
    search: StrictBool
    resource: Annotated[list[CompartmentDefinitionResource], Field(min_length=1)] | None = None

class CompositionAttester(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    mode: Literal['legal', 'official', 'personal', 'professional']
    time: FHIRDateTime | None = None
    party: fhir_types.Reference | None = None
class CompositionRelatesTo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: Literal['appends', 'replaces', 'signs', 'transforms']
    targetIdentifier: fhir_types.Identifier | None = None
    targetReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CompositionRelatesTo':
        _present = sum(1 for _f in ('targetIdentifier', 'targetReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('target[x] requires exactly one value')
        return self
class CompositionEvent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
    detail: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class CompositionSection(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    title: FHIRString | None = None
    code: fhir_types.CodeableConcept | None = None
    author: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    focus: fhir_types.Reference | None = None
    text: fhir_types.Narrative | None = None
    mode: Literal['changes', 'snapshot', 'working'] | None = None
    orderedBy: fhir_types.CodeableConcept | None = None
    entry: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    emptyReason: fhir_types.CodeableConcept | None = None
    section: Annotated[list[CompositionSection], Field(min_length=1)] | None = None
class Composition(DomainResourceModel):
    resourceType: Literal['Composition']
    identifier: fhir_types.Identifier | None = None
    status: Literal['amended', 'entered-in-error', 'final', 'preliminary']
    type: fhir_types.CodeableConcept
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    subject: fhir_types.Reference | None = None
    encounter: fhir_types.Reference | None = None
    date: FHIRDateTime
    author: Annotated[list[fhir_types.Reference], Field(min_length=1)]
    title: FHIRString
    confidentiality: FHIRCode | None = None
    attester: Annotated[list[CompositionAttester], Field(min_length=1)] | None = None
    custodian: fhir_types.Reference | None = None
    relatesTo: Annotated[list[CompositionRelatesTo], Field(min_length=1)] | None = None
    event: Annotated[list[CompositionEvent], Field(min_length=1)] | None = None
    section: Annotated[list[CompositionSection], Field(min_length=1)] | None = None

class ConceptMapGroupElementTargetDependsOn(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    property: StrictStr
    system: StrictStr | None = None
    value: FHIRString
    display: FHIRString | None = None
class ConceptMapGroupElementTarget(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode | None = None
    display: FHIRString | None = None
    equivalence: Literal['disjoint', 'equal', 'equivalent', 'inexact', 'narrower', 'relatedto', 'specializes', 'subsumes', 'unmatched', 'wider']
    comment: FHIRString | None = None
    dependsOn: Annotated[list[ConceptMapGroupElementTargetDependsOn], Field(min_length=1)] | None = None
    product: Annotated[list[ConceptMapGroupElementTargetDependsOn], Field(min_length=1)] | None = None
class ConceptMapGroupElement(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: FHIRCode | None = None
    display: FHIRString | None = None
    target: Annotated[list[ConceptMapGroupElementTarget], Field(min_length=1)] | None = None
class ConceptMapGroupUnmapped(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    mode: Literal['fixed', 'other-map', 'provided']
    code: FHIRCode | None = None
    display: FHIRString | None = None
    url: StrictStr | None = None
class ConceptMapGroup(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    source: StrictStr | None = None
    sourceVersion: FHIRString | None = None
    target: StrictStr | None = None
    targetVersion: FHIRString | None = None
    element: Annotated[list[ConceptMapGroupElement], Field(min_length=1)]
    unmapped: ConceptMapGroupUnmapped | None = None
class ConceptMap(DomainResourceModel):
    resourceType: Literal['ConceptMap']
    url: StrictStr | None = None
    identifier: fhir_types.Identifier | None = None
    version: FHIRString | None = None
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
    sourceUri: StrictStr | None = None
    sourceCanonical: StrictStr | None = None
    targetUri: StrictStr | None = None
    targetCanonical: StrictStr | None = None
    group: Annotated[list[ConceptMapGroup], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ConceptMap':
        _present = sum(1 for _f in ('sourceUri', 'sourceCanonical',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('source[x] allows at most one value')
        _present = sum(1 for _f in ('targetUri', 'targetCanonical',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('target[x] allows at most one value')
        return self

class ConditionStage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    summary: fhir_types.CodeableConcept | None = None
    assessment: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
class ConditionEvidence(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    detail: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class Condition(DomainResourceModel):
    resourceType: Literal['Condition']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    clinicalStatus: fhir_types.CodeableConcept | None = None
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
    recorder: fhir_types.Reference | None = None
    asserter: fhir_types.Reference | None = None
    stage: Annotated[list[ConditionStage], Field(min_length=1)] | None = None
    evidence: Annotated[list[ConditionEvidence], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Condition':
        _present = sum(1 for _f in ('onsetDateTime', 'onsetAge', 'onsetPeriod', 'onsetRange', 'onsetString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('onset[x] allows at most one value')
        _present = sum(1 for _f in ('abatementDateTime', 'abatementAge', 'abatementPeriod', 'abatementRange', 'abatementString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('abatement[x] allows at most one value')
        return self

class ConsentPolicy(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    authority: StrictStr | None = None
    uri: StrictStr | None = None
class ConsentVerification(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    verified: StrictBool
    verifiedWith: fhir_types.Reference | None = None
    verificationDate: FHIRDateTime | None = None
class ConsentProvisionActor(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    role: fhir_types.CodeableConcept
    reference: fhir_types.Reference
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
    type: Literal['deny', 'permit'] | None = None
    period: fhir_types.Period | None = None
    actor: Annotated[list[ConsentProvisionActor], Field(min_length=1)] | None = None
    action: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    securityLabel: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    purpose: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    class_: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = Field(default=None, alias='class')
    code: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    dataPeriod: fhir_types.Period | None = None
    data: Annotated[list[ConsentProvisionData], Field(min_length=1)] | None = None
    provision: Annotated[list[ConsentProvision], Field(min_length=1)] | None = None
class Consent(DomainResourceModel):
    resourceType: Literal['Consent']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'draft', 'entered-in-error', 'inactive', 'proposed', 'rejected']
    scope: fhir_types.CodeableConcept
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)]
    patient: fhir_types.Reference | None = None
    dateTime: FHIRDateTime | None = None
    performer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    organization: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    sourceAttachment: fhir_types.Attachment | None = None
    sourceReference: fhir_types.Reference | None = None
    policy: Annotated[list[ConsentPolicy], Field(min_length=1)] | None = None
    policyRule: fhir_types.CodeableConcept | None = None
    verification: Annotated[list[ConsentVerification], Field(min_length=1)] | None = None
    provision: ConsentProvision | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Consent':
        _present = sum(1 for _f in ('sourceAttachment', 'sourceReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('source[x] allows at most one value')
        return self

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
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    reason: Annotated[list[FHIRString], Field(min_length=1)] | None = None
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

class CoverageClass(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    value: FHIRString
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
    valueQuantity: fhir_types.SimpleQuantity | None = None
    valueMoney: fhir_types.Money | None = None
    exception: Annotated[list[CoverageCostToBeneficiaryException], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'CoverageCostToBeneficiary':
        _present = sum(1 for _f in ('valueQuantity', 'valueMoney',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class Coverage(DomainResourceModel):
    resourceType: Literal['Coverage']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    type: fhir_types.CodeableConcept | None = None
    policyHolder: fhir_types.Reference | None = None
    subscriber: fhir_types.Reference | None = None
    subscriberId: FHIRString | None = None
    beneficiary: fhir_types.Reference
    dependent: FHIRString | None = None
    relationship: fhir_types.CodeableConcept | None = None
    period: fhir_types.Period | None = None
    payor: Annotated[list[fhir_types.Reference], Field(min_length=1)]
    class_: Annotated[list[CoverageClass], Field(min_length=1)] | None = Field(default=None, alias='class')
    order: FHIRPositiveInt | None = None
    network: FHIRString | None = None
    costToBeneficiary: Annotated[list[CoverageCostToBeneficiary], Field(min_length=1)] | None = None
    subrogation: StrictBool | None = None
    contract: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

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
class CoverageEligibilityResponse(DomainResourceModel):
    resourceType: Literal['CoverageEligibilityResponse']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    purpose: Annotated[list[Literal['auth-requirements', 'benefits', 'discovery', 'validation']], Field(min_length=1)]
    patient: fhir_types.Reference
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
class DetectedIssue(DomainResourceModel):
    resourceType: Literal['DetectedIssue']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['amended', 'cancelled', 'corrected', 'entered-in-error', 'final', 'preliminary', 'registered', 'unknown']
    code: fhir_types.CodeableConcept | None = None
    severity: Literal['high', 'low', 'moderate'] | None = None
    patient: fhir_types.Reference | None = None
    identifiedDateTime: FHIRDateTime | None = None
    identifiedPeriod: fhir_types.Period | None = None
    author: fhir_types.Reference | None = None
    implicated: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    evidence: Annotated[list[DetectedIssueEvidence], Field(min_length=1)] | None = None
    detail: FHIRString | None = None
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
    deviceIdentifier: FHIRString | None = None
    issuer: StrictStr | None = None
    jurisdiction: StrictStr | None = None
    carrierAIDC: StrictStr | None = None
    carrierHRF: FHIRString | None = None
    entryType: Literal['barcode', 'card', 'manual', 'rfid', 'self-reported', 'unknown'] | None = None
class DeviceDeviceName(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    type: Literal['manufacturer-name', 'model-name', 'other', 'patient-reported-name', 'udi-label-name', 'user-friendly-name']
class DeviceSpecialization(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    systemType: fhir_types.CodeableConcept
    version: FHIRString | None = None
class DeviceVersion(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    component: fhir_types.Identifier | None = None
    value: FHIRString
class DeviceProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueQuantity: Annotated[list[fhir_types.Quantity], Field(min_length=1)] | None = None
    valueCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class Device(DomainResourceModel):
    resourceType: Literal['Device']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    definition: fhir_types.Reference | None = None
    udiCarrier: Annotated[list[DeviceUdiCarrier], Field(min_length=1)] | None = None
    status: Literal['active', 'entered-in-error', 'inactive', 'unknown'] | None = None
    statusReason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    distinctIdentifier: FHIRString | None = None
    manufacturer: FHIRString | None = None
    manufactureDate: FHIRDateTime | None = None
    expirationDate: FHIRDateTime | None = None
    lotNumber: FHIRString | None = None
    serialNumber: FHIRString | None = None
    deviceName: Annotated[list[DeviceDeviceName], Field(min_length=1)] | None = None
    modelNumber: FHIRString | None = None
    partNumber: FHIRString | None = None
    type: fhir_types.CodeableConcept | None = None
    specialization: Annotated[list[DeviceSpecialization], Field(min_length=1)] | None = None
    version: Annotated[list[DeviceVersion], Field(min_length=1)] | None = None
    property: Annotated[list[DeviceProperty], Field(min_length=1)] | None = None
    patient: fhir_types.Reference | None = None
    owner: fhir_types.Reference | None = None
    contact: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    url: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    safety: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    parent: fhir_types.Reference | None = None

class DeviceDefinitionUdiDeviceIdentifier(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    deviceIdentifier: FHIRString
    issuer: StrictStr
    jurisdiction: StrictStr
class DeviceDefinitionDeviceName(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    type: Literal['manufacturer-name', 'model-name', 'other', 'patient-reported-name', 'udi-label-name', 'user-friendly-name']
class DeviceDefinitionSpecialization(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    systemType: FHIRString
    version: FHIRString | None = None
class DeviceDefinitionCapability(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    description: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class DeviceDefinitionProperty(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    valueQuantity: Annotated[list[fhir_types.Quantity], Field(min_length=1)] | None = None
    valueCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class DeviceDefinitionMaterial(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    substance: fhir_types.CodeableConcept
    alternate: StrictBool | None = None
    allergenicIndicator: StrictBool | None = None
class DeviceDefinition(DomainResourceModel):
    resourceType: Literal['DeviceDefinition']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    udiDeviceIdentifier: Annotated[list[DeviceDefinitionUdiDeviceIdentifier], Field(min_length=1)] | None = None
    manufacturerString: FHIRString | None = None
    manufacturerReference: fhir_types.Reference | None = None
    deviceName: Annotated[list[DeviceDefinitionDeviceName], Field(min_length=1)] | None = None
    modelNumber: FHIRString | None = None
    type: fhir_types.CodeableConcept | None = None
    specialization: Annotated[list[DeviceDefinitionSpecialization], Field(min_length=1)] | None = None
    version: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    safety: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    shelfLifeStorage: Annotated[list[fhir_types.ProductShelfLife], Field(min_length=1)] | None = None
    physicalCharacteristics: fhir_types.ProdCharacteristic | None = None
    languageCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    capability: Annotated[list[DeviceDefinitionCapability], Field(min_length=1)] | None = None
    property: Annotated[list[DeviceDefinitionProperty], Field(min_length=1)] | None = None
    owner: fhir_types.Reference | None = None
    contact: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    url: StrictStr | None = None
    onlineInformation: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    quantity: fhir_types.Quantity | None = None
    parentDevice: fhir_types.Reference | None = None
    material: Annotated[list[DeviceDefinitionMaterial], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'DeviceDefinition':
        _present = sum(1 for _f in ('manufacturerString', 'manufacturerReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('manufacturer[x] allows at most one value')
        return self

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
    source: fhir_types.Reference | None = None
    parent: fhir_types.Reference | None = None
    operationalStatus: Literal['entered-in-error', 'off', 'on', 'standby'] | None = None
    color: Literal['black', 'blue', 'cyan', 'green', 'magenta', 'red', 'white', 'yellow'] | None = None
    category: Literal['calculation', 'measurement', 'setting', 'unspecified']
    measurementPeriod: fhir_types.Timing | None = None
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
    priorRequest: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    groupIdentifier: fhir_types.Identifier | None = None
    status: Literal['active', 'completed', 'draft', 'entered-in-error', 'on-hold', 'revoked', 'unknown'] | None = None
    intent: Literal['directive', 'filler-order', 'instance-order', 'option', 'order', 'original-order', 'plan', 'proposal', 'reflex-order']
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    codeReference: fhir_types.Reference | None = None
    codeCodeableConcept: fhir_types.CodeableConcept | None = None
    parameter: Annotated[list[DeviceRequestParameter], Field(min_length=1)] | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrencePeriod: fhir_types.Period | None = None
    occurrenceTiming: fhir_types.Timing | None = None
    authoredOn: FHIRDateTime | None = None
    requester: fhir_types.Reference | None = None
    performerType: fhir_types.CodeableConcept | None = None
    performer: fhir_types.Reference | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    insurance: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    relevantHistory: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'DeviceRequest':
        _present = sum(1 for _f in ('codeReference', 'codeCodeableConcept',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('code[x] requires exactly one value')
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrencePeriod', 'occurrenceTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurrence[x] allows at most one value')
        return self

class DeviceUseStatement(DomainResourceModel):
    resourceType: Literal['DeviceUseStatement']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['active', 'completed', 'entered-in-error', 'intended', 'on-hold', 'stopped']
    subject: fhir_types.Reference
    derivedFrom: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    timingTiming: fhir_types.Timing | None = None
    timingPeriod: fhir_types.Period | None = None
    timingDateTime: FHIRDateTime | None = None
    recordedOn: FHIRDateTime | None = None
    source: fhir_types.Reference | None = None
    device: fhir_types.Reference
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    bodySite: fhir_types.CodeableConcept | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'DeviceUseStatement':
        _present = sum(1 for _f in ('timingTiming', 'timingPeriod', 'timingDateTime',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('timing[x] allows at most one value')
        return self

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
    status: Literal['amended', 'appended', 'cancelled', 'corrected', 'entered-in-error', 'final', 'partial', 'preliminary', 'registered', 'unknown']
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
    imagingStudy: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    media: Annotated[list[DiagnosticReportMedia], Field(min_length=1)] | None = None
    conclusion: FHIRString | None = None
    conclusionCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    presentedForm: Annotated[list[fhir_types.Attachment], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'DiagnosticReport':
        _present = sum(1 for _f in ('effectiveDateTime', 'effectivePeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('effective[x] allows at most one value')
        return self

class DocumentManifestRelated(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: fhir_types.Identifier | None = None
    ref: fhir_types.Reference | None = None
class DocumentManifest(DomainResourceModel):
    resourceType: Literal['DocumentManifest']
    masterIdentifier: fhir_types.Identifier | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['current', 'entered-in-error', 'superseded']
    type: fhir_types.CodeableConcept | None = None
    subject: fhir_types.Reference | None = None
    created: FHIRDateTime | None = None
    author: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    recipient: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    source: StrictStr | None = None
    description: FHIRString | None = None
    content: Annotated[list[fhir_types.Reference], Field(min_length=1)]
    related: Annotated[list[DocumentManifestRelated], Field(min_length=1)] | None = None

class DocumentReferenceRelatesTo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: Literal['appends', 'replaces', 'signs', 'transforms']
    target: fhir_types.Reference
class DocumentReferenceContent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    attachment: fhir_types.Attachment
    format: fhir_types.Coding | None = None
class DocumentReferenceContext(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    encounter: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    event: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
    facilityType: fhir_types.CodeableConcept | None = None
    practiceSetting: fhir_types.CodeableConcept | None = None
    sourcePatientInfo: fhir_types.Reference | None = None
    related: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class DocumentReference(DomainResourceModel):
    resourceType: Literal['DocumentReference']
    masterIdentifier: fhir_types.Identifier | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['current', 'entered-in-error', 'superseded']
    docStatus: Literal['amended', 'entered-in-error', 'final', 'preliminary'] | None = None
    type: fhir_types.CodeableConcept | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    subject: fhir_types.Reference | None = None
    date: FHIRInstant | None = None
    author: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    authenticator: fhir_types.Reference | None = None
    custodian: fhir_types.Reference | None = None
    relatesTo: Annotated[list[DocumentReferenceRelatesTo], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    securityLabel: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    content: Annotated[list[DocumentReferenceContent], Field(min_length=1)]
    context: DocumentReferenceContext | None = None

class EncounterStatusHistory(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    status: Literal['arrived', 'cancelled', 'entered-in-error', 'finished', 'in-progress', 'onleave', 'planned', 'triaged', 'unknown']
    period: fhir_types.Period
class EncounterClassHistory(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    class_: fhir_types.Coding = Field(alias='class')
    period: fhir_types.Period
class EncounterParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
    individual: fhir_types.Reference | None = None
class EncounterDiagnosis(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    condition: fhir_types.Reference
    use: fhir_types.CodeableConcept | None = None
    rank: FHIRPositiveInt | None = None
class EncounterHospitalization(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    preAdmissionIdentifier: fhir_types.Identifier | None = None
    origin: fhir_types.Reference | None = None
    admitSource: fhir_types.CodeableConcept | None = None
    reAdmission: fhir_types.CodeableConcept | None = None
    dietPreference: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    specialCourtesy: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    specialArrangement: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    destination: fhir_types.Reference | None = None
    dischargeDisposition: fhir_types.CodeableConcept | None = None
class EncounterLocation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    location: fhir_types.Reference
    status: Literal['active', 'completed', 'planned', 'reserved'] | None = None
    physicalType: fhir_types.CodeableConcept | None = None
    period: fhir_types.Period | None = None
class Encounter(DomainResourceModel):
    resourceType: Literal['Encounter']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['arrived', 'cancelled', 'entered-in-error', 'finished', 'in-progress', 'onleave', 'planned', 'triaged', 'unknown']
    statusHistory: Annotated[list[EncounterStatusHistory], Field(min_length=1)] | None = None
    class_: fhir_types.Coding = Field(alias='class')
    classHistory: Annotated[list[EncounterClassHistory], Field(min_length=1)] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    serviceType: fhir_types.CodeableConcept | None = None
    priority: fhir_types.CodeableConcept | None = None
    subject: fhir_types.Reference | None = None
    episodeOfCare: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    participant: Annotated[list[EncounterParticipant], Field(min_length=1)] | None = None
    appointment: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
    length: fhir_types.Duration | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    diagnosis: Annotated[list[EncounterDiagnosis], Field(min_length=1)] | None = None
    account: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    hospitalization: EncounterHospitalization | None = None
    location: Annotated[list[EncounterLocation], Field(min_length=1)] | None = None
    serviceProvider: fhir_types.Reference | None = None
    partOf: fhir_types.Reference | None = None

class Endpoint(DomainResourceModel):
    resourceType: Literal['Endpoint']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'entered-in-error', 'error', 'off', 'suspended', 'test']
    connectionType: fhir_types.Coding
    name: FHIRString | None = None
    managingOrganization: fhir_types.Reference | None = None
    contact: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
    payloadType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)]
    payloadMimeType: Annotated[list[FHIRCode], Field(min_length=1)] | None = None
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
class EpisodeOfCareDiagnosis(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    condition: fhir_types.Reference
    role: fhir_types.CodeableConcept | None = None
    rank: FHIRPositiveInt | None = None
class EpisodeOfCare(DomainResourceModel):
    resourceType: Literal['EpisodeOfCare']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'entered-in-error', 'finished', 'onhold', 'planned', 'waitlist']
    statusHistory: Annotated[list[EpisodeOfCareStatusHistory], Field(min_length=1)] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    diagnosis: Annotated[list[EpisodeOfCareDiagnosis], Field(min_length=1)] | None = None
    patient: fhir_types.Reference
    managingOrganization: fhir_types.Reference | None = None
    period: fhir_types.Period | None = None
    referralRequest: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    careManager: fhir_types.Reference | None = None
    team: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    account: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class EventDefinition(DomainResourceModel):
    resourceType: Literal['EventDefinition']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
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
    usage: FHIRString | None = None
    copyright: StrictStr | None = None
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
    description: FHIRString | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    numberOfStudies: FHIRUnsignedInt | None = None
    numberOfParticipants: FHIRUnsignedInt | None = None
    knownDataCount: FHIRUnsignedInt | None = None
class EvidenceStatisticAttributeEstimate(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: FHIRString | None = None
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
    description: FHIRString | None = None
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
    description: FHIRString | None = None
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
    title: FHIRString | None = None
    citeAsReference: fhir_types.Reference | None = None
    citeAsMarkdown: StrictStr | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    date: FHIRDateTime | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    assertion: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    variableDefinition: Annotated[list[EvidenceVariableDefinition], Field(min_length=1)]
    synthesisType: fhir_types.CodeableConcept | None = None
    studyType: fhir_types.CodeableConcept | None = None
    statistic: Annotated[list[EvidenceStatistic], Field(min_length=1)] | None = None
    certainty: Annotated[list[EvidenceCertainty], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Evidence':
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
class EvidenceReportRelatesTo(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: Literal['amendedWith', 'amends', 'appendedWith', 'appends', 'replacedWith', 'replaces', 'transformedWith', 'transforms']
    targetIdentifier: fhir_types.Identifier | None = None
    targetReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'EvidenceReportRelatesTo':
        _present = sum(1 for _f in ('targetIdentifier', 'targetReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('target[x] requires exactly one value')
        return self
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

class EvidenceVariableCharacteristicTimeFromStart(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    quantity: fhir_types.Quantity | None = None
    range: fhir_types.Range | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
class EvidenceVariableCharacteristic(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    definitionReference: fhir_types.Reference | None = None
    definitionCanonical: StrictStr | None = None
    definitionCodeableConcept: fhir_types.CodeableConcept | None = None
    definitionExpression: fhir_types.Expression | None = None
    method: fhir_types.CodeableConcept | None = None
    device: fhir_types.Reference | None = None
    exclude: StrictBool | None = None
    timeFromStart: EvidenceVariableCharacteristicTimeFromStart | None = None
    groupMeasure: Literal['mean', 'mean-of-mean', 'mean-of-median', 'median', 'median-of-mean', 'median-of-median'] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'EvidenceVariableCharacteristic':
        _present = sum(1 for _f in ('definitionReference', 'definitionCanonical', 'definitionCodeableConcept', 'definitionExpression',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('definition[x] requires exactly one value')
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
    name: FHIRString | None = None
    title: FHIRString | None = None
    shortTitle: FHIRString | None = None
    subtitle: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    date: FHIRDateTime | None = None
    description: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    author: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    editor: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    reviewer: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    endorser: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    actual: StrictBool | None = None
    characteristicCombination: Literal['intersection', 'union'] | None = None
    characteristic: Annotated[list[EvidenceVariableCharacteristic], Field(min_length=1)] | None = None
    handling: Literal['continuous', 'dichotomous', 'ordinal', 'polychotomous'] | None = None
    category: Annotated[list[EvidenceVariableCategory], Field(min_length=1)] | None = None

class ExampleScenarioActor(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    actorId: FHIRString
    type: Literal['entity', 'person']
    name: FHIRString | None = None
    description: StrictStr | None = None
class ExampleScenarioInstanceVersion(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    versionId: FHIRString
    description: StrictStr
class ExampleScenarioInstanceContainedInstance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    resourceId: FHIRString
    versionId: FHIRString | None = None
class ExampleScenarioInstance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    resourceId: FHIRString
    resourceType: FHIRCode
    name: FHIRString | None = None
    description: StrictStr | None = None
    version: Annotated[list[ExampleScenarioInstanceVersion], Field(min_length=1)] | None = None
    containedInstance: Annotated[list[ExampleScenarioInstanceContainedInstance], Field(min_length=1)] | None = None
class ExampleScenarioProcessStepOperation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    number: FHIRString
    type: FHIRString | None = None
    name: FHIRString | None = None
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
    process: Annotated[list[ExampleScenarioProcess], Field(min_length=1)] | None = None
    pause: StrictBool | None = None
    operation: ExampleScenarioProcessStepOperation | None = None
    alternative: Annotated[list[ExampleScenarioProcessStepAlternative], Field(min_length=1)] | None = None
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
    name: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    copyright: StrictStr | None = None
    purpose: StrictStr | None = None
    actor: Annotated[list[ExampleScenarioActor], Field(min_length=1)] | None = None
    instance: Annotated[list[ExampleScenarioInstance], Field(min_length=1)] | None = None
    process: Annotated[list[ExampleScenarioProcess], Field(min_length=1)] | None = None
    workflow: Annotated[list[StrictStr], Field(min_length=1)] | None = None

class ExplanationOfBenefitRelated(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    claim: fhir_types.Reference | None = None
    relationship: fhir_types.CodeableConcept | None = None
    reference: fhir_types.Identifier | None = None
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
    qualification: fhir_types.CodeableConcept | None = None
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
    reason: fhir_types.Coding | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ExplanationOfBenefitSupportingInfo':
        _present = sum(1 for _f in ('timingDate', 'timingPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('timing[x] allows at most one value')
        _present = sum(1 for _f in ('valueBoolean', 'valueString', 'valueQuantity', 'valueAttachment', 'valueReference',) if getattr(self, _f) is not None)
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
    packageCode: fhir_types.CodeableConcept | None = None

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
class ExplanationOfBenefitItemAdjudication(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept
    reason: fhir_types.CodeableConcept | None = None
    amount: fhir_types.Money | None = None
    value: FHIRDecimal | None = None
class ExplanationOfBenefitItemDetailSubDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    revenue: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    programCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    net: fhir_types.Money | None = None
    udi: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    adjudication: Annotated[list[ExplanationOfBenefitItemAdjudication], Field(min_length=1)] | None = None
class ExplanationOfBenefitItemDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt
    revenue: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    programCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    net: fhir_types.Money | None = None
    udi: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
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
    revenue: fhir_types.CodeableConcept | None = None
    category: fhir_types.CodeableConcept | None = None
    productOrService: fhir_types.CodeableConcept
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
    net: fhir_types.Money | None = None
    udi: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    bodySite: fhir_types.CodeableConcept | None = None
    subSite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    encounter: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    adjudication: Annotated[list[ExplanationOfBenefitItemAdjudication], Field(min_length=1)] | None = None
    detail: Annotated[list[ExplanationOfBenefitItemDetail], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ExplanationOfBenefitItem':
        _present = sum(1 for _f in ('servicedDate', 'servicedPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('serviced[x] allows at most one value')
        _present = sum(1 for _f in ('locationCodeableConcept', 'locationAddress', 'locationReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('location[x] allows at most one value')
        return self
class ExplanationOfBenefitAddItemDetailSubDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    productOrService: fhir_types.CodeableConcept
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    net: fhir_types.Money | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    adjudication: Annotated[list[ExplanationOfBenefitItemAdjudication], Field(min_length=1)] | None = None
class ExplanationOfBenefitAddItemDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    productOrService: fhir_types.CodeableConcept
    modifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    unitPrice: fhir_types.Money | None = None
    factor: FHIRDecimal | None = None
    net: fhir_types.Money | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    adjudication: Annotated[list[ExplanationOfBenefitItemAdjudication], Field(min_length=1)] | None = None
    subDetail: Annotated[list[ExplanationOfBenefitAddItemDetailSubDetail], Field(min_length=1)] | None = None
class ExplanationOfBenefitAddItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    detailSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    subDetailSequence: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
    provider: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    productOrService: fhir_types.CodeableConcept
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
    net: fhir_types.Money | None = None
    bodySite: fhir_types.CodeableConcept | None = None
    subSite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    noteNumber: Annotated[list[FHIRPositiveInt], Field(min_length=1)] | None = None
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
    type: Literal['display', 'print', 'printoper'] | None = None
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
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    type: fhir_types.CodeableConcept
    subType: fhir_types.CodeableConcept | None = None
    use: Literal['claim', 'preauthorization', 'predetermination']
    patient: fhir_types.Reference
    billablePeriod: fhir_types.Period | None = None
    created: FHIRDateTime
    enterer: fhir_types.Reference | None = None
    insurer: fhir_types.Reference
    provider: fhir_types.Reference
    priority: fhir_types.CodeableConcept | None = None
    fundsReserveRequested: fhir_types.CodeableConcept | None = None
    fundsReserve: fhir_types.CodeableConcept | None = None
    related: Annotated[list[ExplanationOfBenefitRelated], Field(min_length=1)] | None = None
    prescription: fhir_types.Reference | None = None
    originalPrescription: fhir_types.Reference | None = None
    payee: ExplanationOfBenefitPayee | None = None
    referral: fhir_types.Reference | None = None
    facility: fhir_types.Reference | None = None
    claim: fhir_types.Reference | None = None
    claimResponse: fhir_types.Reference | None = None
    outcome: Literal['complete', 'error', 'partial', 'queued']
    disposition: FHIRString | None = None
    preAuthRef: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    preAuthRefPeriod: Annotated[list[fhir_types.Period], Field(min_length=1)] | None = None
    careTeam: Annotated[list[ExplanationOfBenefitCareTeam], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[ExplanationOfBenefitSupportingInfo], Field(min_length=1)] | None = None
    diagnosis: Annotated[list[ExplanationOfBenefitDiagnosis], Field(min_length=1)] | None = None
    procedure: Annotated[list[ExplanationOfBenefitProcedure], Field(min_length=1)] | None = None
    precedence: FHIRPositiveInt | None = None
    insurance: Annotated[list[ExplanationOfBenefitInsurance], Field(min_length=1)]
    accident: ExplanationOfBenefitAccident | None = None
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
class FamilyMemberHistory(DomainResourceModel):
    resourceType: Literal['FamilyMemberHistory']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiatesUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    status: Literal['completed', 'entered-in-error', 'health-unknown', 'partial']
    dataAbsentReason: fhir_types.CodeableConcept | None = None
    patient: fhir_types.Reference
    date: FHIRDateTime | None = None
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
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    condition: Annotated[list[FamilyMemberHistoryCondition], Field(min_length=1)] | None = None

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
    priority: fhir_types.CodeableConcept | None = None
    description: fhir_types.CodeableConcept
    subject: fhir_types.Reference
    startDate: FHIRDate | None = None
    startCodeableConcept: fhir_types.CodeableConcept | None = None
    target: Annotated[list[GoalTarget], Field(min_length=1)] | None = None
    statusDate: FHIRDate | None = None
    statusReason: FHIRString | None = None
    expressedBy: fhir_types.Reference | None = None
    addresses: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    outcomeCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    outcomeReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Goal':
        _present = sum(1 for _f in ('startDate', 'startCodeableConcept',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('start[x] allows at most one value')
        return self

class GraphDefinitionLinkTargetCompartment(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    use: Literal['condition', 'requirement']
    code: Literal['Device', 'Encounter', 'Patient', 'Practitioner', 'RelatedPerson']
    rule: Literal['custom', 'different', 'identical', 'matching']
    expression: FHIRString | None = None
    description: FHIRString | None = None
class GraphDefinitionLinkTarget(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: FHIRCode
    params: FHIRString | None = None
    profile: StrictStr | None = None
    compartment: Annotated[list[GraphDefinitionLinkTargetCompartment], Field(min_length=1)] | None = None
    link: Annotated[list[GraphDefinitionLink], Field(min_length=1)] | None = None
class GraphDefinitionLink(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    path: FHIRString | None = None
    sliceName: FHIRString | None = None
    min: FHIRInteger | None = None
    max: FHIRString | None = None
    description: FHIRString | None = None
    target: Annotated[list[GraphDefinitionLinkTarget], Field(min_length=1)] | None = None
class GraphDefinition(DomainResourceModel):
    resourceType: Literal['GraphDefinition']
    url: StrictStr | None = None
    version: FHIRString | None = None
    name: FHIRString
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    start: FHIRCode
    profile: StrictStr | None = None
    link: Annotated[list[GraphDefinitionLink], Field(min_length=1)] | None = None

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
    type: Literal['animal', 'device', 'medication', 'person', 'practitioner', 'substance']
    actual: StrictBool
    code: fhir_types.CodeableConcept | None = None
    name: FHIRString | None = None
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
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    evaluationMessage: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    outputParameters: fhir_types.Reference | None = None
    result: fhir_types.Reference | None = None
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
class HealthcareServiceAvailableTime(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    daysOfWeek: Annotated[list[Literal['fri', 'mon', 'sat', 'sun', 'thu', 'tue', 'wed']], Field(min_length=1)] | None = None
    allDay: StrictBool | None = None
    availableStartTime: FHIRTime | None = None
    availableEndTime: FHIRTime | None = None
class HealthcareServiceNotAvailable(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: FHIRString
    during: fhir_types.Period | None = None
class HealthcareService(DomainResourceModel):
    resourceType: Literal['HealthcareService']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    providedBy: fhir_types.Reference | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    specialty: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    location: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    comment: FHIRString | None = None
    extraDetails: StrictStr | None = None
    photo: fhir_types.Attachment | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    coverageArea: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    serviceProvisionCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    eligibility: Annotated[list[HealthcareServiceEligibility], Field(min_length=1)] | None = None
    program: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    characteristic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    communication: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    referralMethod: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    appointmentRequired: StrictBool | None = None
    availableTime: Annotated[list[HealthcareServiceAvailableTime], Field(min_length=1)] | None = None
    notAvailable: Annotated[list[HealthcareServiceNotAvailable], Field(min_length=1)] | None = None
    availabilityExceptions: FHIRString | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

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
    modality: fhir_types.Coding
    description: FHIRString | None = None
    numberOfInstances: FHIRUnsignedInt | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    bodySite: fhir_types.Coding | None = None
    laterality: fhir_types.Coding | None = None
    specimen: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    started: FHIRDateTime | None = None
    performer: Annotated[list[ImagingStudySeriesPerformer], Field(min_length=1)] | None = None
    instance: Annotated[list[ImagingStudySeriesInstance], Field(min_length=1)] | None = None
class ImagingStudy(DomainResourceModel):
    resourceType: Literal['ImagingStudy']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['available', 'cancelled', 'entered-in-error', 'registered', 'unknown']
    modality: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    started: FHIRDateTime | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    referrer: fhir_types.Reference | None = None
    interpreter: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    numberOfSeries: FHIRUnsignedInt | None = None
    numberOfInstances: FHIRUnsignedInt | None = None
    procedureReference: fhir_types.Reference | None = None
    procedureCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    series: Annotated[list[ImagingStudySeries], Field(min_length=1)] | None = None

class ImmunizationPerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class ImmunizationEducation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    documentType: FHIRString | None = None
    reference: StrictStr | None = None
    publicationDate: FHIRDateTime | None = None
    presentationDate: FHIRDateTime | None = None
class ImmunizationReaction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    date: FHIRDateTime | None = None
    detail: fhir_types.Reference | None = None
    reported: StrictBool | None = None
class ImmunizationProtocolApplied(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    series: FHIRString | None = None
    authority: fhir_types.Reference | None = None
    targetDisease: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    doseNumberPositiveInt: FHIRPositiveInt | None = None
    doseNumberString: FHIRString | None = None
    seriesDosesPositiveInt: FHIRPositiveInt | None = None
    seriesDosesString: FHIRString | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ImmunizationProtocolApplied':
        _present = sum(1 for _f in ('doseNumberPositiveInt', 'doseNumberString',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('doseNumber[x] requires exactly one value')
        _present = sum(1 for _f in ('seriesDosesPositiveInt', 'seriesDosesString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('seriesDoses[x] allows at most one value')
        return self
class Immunization(DomainResourceModel):
    resourceType: Literal['Immunization']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['completed', 'entered-in-error', 'not-done']
    statusReason: fhir_types.CodeableConcept | None = None
    vaccineCode: fhir_types.CodeableConcept
    patient: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrenceString: FHIRString | None = None
    recorded: FHIRDateTime | None = None
    primarySource: StrictBool | None = None
    reportOrigin: fhir_types.CodeableConcept | None = None
    location: fhir_types.Reference | None = None
    manufacturer: fhir_types.Reference | None = None
    lotNumber: FHIRString | None = None
    expirationDate: FHIRDate | None = None
    site: fhir_types.CodeableConcept | None = None
    route: fhir_types.CodeableConcept | None = None
    doseQuantity: fhir_types.SimpleQuantity | None = None
    performer: Annotated[list[ImmunizationPerformer], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    isSubpotent: StrictBool | None = None
    subpotentReason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    education: Annotated[list[ImmunizationEducation], Field(min_length=1)] | None = None
    programEligibility: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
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
    description: FHIRString | None = None
    series: FHIRString | None = None
    doseNumberPositiveInt: FHIRPositiveInt | None = None
    doseNumberString: FHIRString | None = None
    seriesDosesPositiveInt: FHIRPositiveInt | None = None
    seriesDosesString: FHIRString | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ImmunizationEvaluation':
        _present = sum(1 for _f in ('doseNumberPositiveInt', 'doseNumberString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('doseNumber[x] allows at most one value')
        _present = sum(1 for _f in ('seriesDosesPositiveInt', 'seriesDosesString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('seriesDoses[x] allows at most one value')
        return self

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
    targetDisease: fhir_types.CodeableConcept | None = None
    contraindicatedVaccineCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    forecastStatus: fhir_types.CodeableConcept
    forecastReason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    dateCriterion: Annotated[list[ImmunizationRecommendationRecommendationDateCriterion], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    series: FHIRString | None = None
    doseNumberPositiveInt: FHIRPositiveInt | None = None
    doseNumberString: FHIRString | None = None
    seriesDosesPositiveInt: FHIRPositiveInt | None = None
    seriesDosesString: FHIRString | None = None
    supportingImmunization: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    supportingPatientInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ImmunizationRecommendationRecommendation':
        _present = sum(1 for _f in ('doseNumberPositiveInt', 'doseNumberString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('doseNumber[x] allows at most one value')
        _present = sum(1 for _f in ('seriesDosesPositiveInt', 'seriesDosesString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('seriesDoses[x] allows at most one value')
        return self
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
    description: FHIRString | None = None
class ImplementationGuideDefinitionResource(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    reference: fhir_types.Reference
    fhirVersion: Annotated[list[Literal['0.0.80', '0.0.81', '0.0.82', '0.01', '0.05', '0.06', '0.11', '0.4.0', '0.5.0', '1.0.0', '1.0.1', '1.0.2', '1.1.0', '1.4.0', '1.6.0', '1.8.0', '3.0.0', '3.0.1', '3.0.2', '3.3.0', '3.5.0', '4.0.0', '4.0.1', '4.1.0', '4.3.0', '4.3.0-cibuild', '4.3.0-snapshot1']], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    description: FHIRString | None = None
    exampleBoolean: StrictBool | None = None
    exampleCanonical: StrictStr | None = None
    groupingId: FHIRId | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ImplementationGuideDefinitionResource':
        _present = sum(1 for _f in ('exampleBoolean', 'exampleCanonical',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('example[x] allows at most one value')
        return self
class ImplementationGuideDefinitionPage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    nameUrl: StrictStr | None = None
    nameReference: fhir_types.Reference | None = None
    title: FHIRString
    generation: Literal['generated', 'html', 'markdown', 'xml']
    page: Annotated[list[ImplementationGuideDefinitionPage], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ImplementationGuideDefinitionPage':
        _present = sum(1 for _f in ('nameUrl', 'nameReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('name[x] requires exactly one value')
        return self
class ImplementationGuideDefinitionParameter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: Literal['apply', 'expansion-parameter', 'generate-json', 'generate-turtle', 'generate-xml', 'html-template', 'path-pages', 'path-resource', 'path-tx-cache', 'rule-broken-links']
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
    resource: Annotated[list[ImplementationGuideDefinitionResource], Field(min_length=1)]
    page: ImplementationGuideDefinitionPage | None = None
    parameter: Annotated[list[ImplementationGuideDefinitionParameter], Field(min_length=1)] | None = None
    template: Annotated[list[ImplementationGuideDefinitionTemplate], Field(min_length=1)] | None = None
class ImplementationGuideManifestResource(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    reference: fhir_types.Reference
    exampleBoolean: StrictBool | None = None
    exampleCanonical: StrictStr | None = None
    relativePath: StrictStr | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ImplementationGuideManifestResource':
        _present = sum(1 for _f in ('exampleBoolean', 'exampleCanonical',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('example[x] allows at most one value')
        return self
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
    version: FHIRString | None = None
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
    copyright: StrictStr | None = None
    packageId: FHIRId
    license: FHIRCode | None = None
    fhirVersion: Annotated[list[Literal['0.0.80', '0.0.81', '0.0.82', '0.01', '0.05', '0.06', '0.11', '0.4.0', '0.5.0', '1.0.0', '1.0.1', '1.0.2', '1.1.0', '1.4.0', '1.6.0', '1.8.0', '3.0.0', '3.0.1', '3.0.2', '3.3.0', '3.5.0', '4.0.0', '4.0.1', '4.1.0', '4.3.0', '4.3.0-cibuild', '4.3.0-snapshot1']], Field(min_length=1)]
    dependsOn: Annotated[list[ImplementationGuideDependsOn], Field(min_length=1)] | None = None
    global_: Annotated[list[ImplementationGuideGlobal], Field(min_length=1)] | None = Field(default=None, alias='global')
    definition: ImplementationGuideDefinition | None = None
    manifest: ImplementationGuideManifest | None = None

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
    substance: fhir_types.CodeableReference | None = None
    strengthRatio: fhir_types.Ratio | None = None
    strengthRatioRange: fhir_types.RatioRange | None = None
    measurementPoint: FHIRString | None = None
    country: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'IngredientSubstanceStrengthReferenceStrength':
        _present = sum(1 for _f in ('strengthRatio', 'strengthRatioRange',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('strength[x] requires exactly one value')
        return self
class IngredientSubstanceStrength(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    presentationRatio: fhir_types.Ratio | None = None
    presentationRatioRange: fhir_types.RatioRange | None = None
    textPresentation: FHIRString | None = None
    concentrationRatio: fhir_types.Ratio | None = None
    concentrationRatioRange: fhir_types.RatioRange | None = None
    textConcentration: FHIRString | None = None
    measurementPoint: FHIRString | None = None
    country: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    referenceStrength: Annotated[list[IngredientSubstanceStrengthReferenceStrength], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'IngredientSubstanceStrength':
        _present = sum(1 for _f in ('presentationRatio', 'presentationRatioRange',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('presentation[x] allows at most one value')
        _present = sum(1 for _f in ('concentrationRatio', 'concentrationRatioRange',) if getattr(self, _f) is not None)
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
    allergenicIndicator: StrictBool | None = None
    manufacturer: Annotated[list[IngredientManufacturer], Field(min_length=1)] | None = None
    substance: IngredientSubstance

class InsurancePlanContact(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    purpose: fhir_types.CodeableConcept | None = None
    name: fhir_types.HumanName | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    address: fhir_types.Address | None = None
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
    contact: Annotated[list[InsurancePlanContact], Field(min_length=1)] | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    network: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    coverage: Annotated[list[InsurancePlanCoverage], Field(min_length=1)] | None = None
    plan: Annotated[list[InsurancePlanPlan], Field(min_length=1)] | None = None

class InvoiceParticipant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    role: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
class InvoiceLineItemPriceComponent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['base', 'deduction', 'discount', 'informational', 'surcharge', 'tax']
    code: fhir_types.CodeableConcept | None = None
    factor: FHIRDecimal | None = None
    amount: fhir_types.Money | None = None
class InvoiceLineItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    sequence: FHIRPositiveInt | None = None
    chargeItemReference: fhir_types.Reference | None = None
    chargeItemCodeableConcept: fhir_types.CodeableConcept | None = None
    priceComponent: Annotated[list[InvoiceLineItemPriceComponent], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'InvoiceLineItem':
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
    participant: Annotated[list[InvoiceParticipant], Field(min_length=1)] | None = None
    issuer: fhir_types.Reference | None = None
    account: fhir_types.Reference | None = None
    lineItem: Annotated[list[InvoiceLineItem], Field(min_length=1)] | None = None
    totalPriceComponent: Annotated[list[InvoiceLineItemPriceComponent], Field(min_length=1)] | None = None
    totalNet: fhir_types.Money | None = None
    totalGross: fhir_types.Money | None = None
    paymentTerms: StrictStr | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

class Library(DomainResourceModel):
    resourceType: Literal['Library']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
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
    usage: FHIRString | None = None
    copyright: StrictStr | None = None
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
    subject: fhir_types.Reference | None = None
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
class LocationHoursOfOperation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    daysOfWeek: Annotated[list[Literal['fri', 'mon', 'sat', 'sun', 'thu', 'tue', 'wed']], Field(min_length=1)] | None = None
    allDay: StrictBool | None = None
    openingTime: FHIRTime | None = None
    closingTime: FHIRTime | None = None
class Location(DomainResourceModel):
    resourceType: Literal['Location']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'inactive', 'suspended'] | None = None
    operationalStatus: fhir_types.Coding | None = None
    name: FHIRString | None = None
    alias: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    mode: Literal['instance', 'kind'] | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    address: fhir_types.Address | None = None
    physicalType: fhir_types.CodeableConcept | None = None
    position: LocationPosition | None = None
    managingOrganization: fhir_types.Reference | None = None
    partOf: fhir_types.Reference | None = None
    hoursOfOperation: Annotated[list[LocationHoursOfOperation], Field(min_length=1)] | None = None
    availabilityExceptions: FHIRString | None = None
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
    valueAttachment: fhir_types.Attachment | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ManufacturedItemDefinitionProperty':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueQuantity', 'valueDate', 'valueBoolean', 'valueAttachment',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class ManufacturedItemDefinition(DomainResourceModel):
    resourceType: Literal['ManufacturedItemDefinition']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    manufacturedDoseForm: fhir_types.CodeableConcept
    unitOfPresentation: fhir_types.CodeableConcept | None = None
    manufacturer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    ingredient: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    property: Annotated[list[ManufacturedItemDefinitionProperty], Field(min_length=1)] | None = None

class MeasureGroupPopulation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    description: FHIRString | None = None
    criteria: fhir_types.Expression
class MeasureGroupStratifierComponent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    description: FHIRString | None = None
    criteria: fhir_types.Expression
class MeasureGroupStratifier(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    description: FHIRString | None = None
    criteria: fhir_types.Expression | None = None
    component: Annotated[list[MeasureGroupStratifierComponent], Field(min_length=1)] | None = None
class MeasureGroup(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    description: FHIRString | None = None
    population: Annotated[list[MeasureGroupPopulation], Field(min_length=1)] | None = None
    stratifier: Annotated[list[MeasureGroupStratifier], Field(min_length=1)] | None = None
class MeasureSupplementalData(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    usage: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    criteria: fhir_types.Expression
class Measure(DomainResourceModel):
    resourceType: Literal['Measure']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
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
    usage: FHIRString | None = None
    copyright: StrictStr | None = None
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
    compositeScoring: fhir_types.CodeableConcept | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    riskAdjustment: FHIRString | None = None
    rateAggregation: FHIRString | None = None
    rationale: StrictStr | None = None
    clinicalRecommendationStatement: StrictStr | None = None
    improvementNotation: fhir_types.CodeableConcept | None = None
    definition: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    guidance: StrictStr | None = None
    group: Annotated[list[MeasureGroup], Field(min_length=1)] | None = None
    supplementalData: Annotated[list[MeasureSupplementalData], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Measure':
        _present = sum(1 for _f in ('subjectCodeableConcept', 'subjectReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('subject[x] allows at most one value')
        return self

class MeasureReportGroupPopulation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    count: FHIRInteger | None = None
    subjectResults: fhir_types.Reference | None = None
class MeasureReportGroupStratifierStratumComponent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    value: fhir_types.CodeableConcept
class MeasureReportGroupStratifierStratumPopulation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    count: FHIRInteger | None = None
    subjectResults: fhir_types.Reference | None = None
class MeasureReportGroupStratifierStratum(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    value: fhir_types.CodeableConcept | None = None
    component: Annotated[list[MeasureReportGroupStratifierStratumComponent], Field(min_length=1)] | None = None
    population: Annotated[list[MeasureReportGroupStratifierStratumPopulation], Field(min_length=1)] | None = None
    measureScore: fhir_types.Quantity | None = None
class MeasureReportGroupStratifier(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    stratum: Annotated[list[MeasureReportGroupStratifierStratum], Field(min_length=1)] | None = None
class MeasureReportGroup(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    population: Annotated[list[MeasureReportGroupPopulation], Field(min_length=1)] | None = None
    measureScore: fhir_types.Quantity | None = None
    stratifier: Annotated[list[MeasureReportGroupStratifier], Field(min_length=1)] | None = None
class MeasureReport(DomainResourceModel):
    resourceType: Literal['MeasureReport']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['complete', 'error', 'pending']
    type: Literal['data-collection', 'individual', 'subject-list', 'summary']
    measure: StrictStr
    subject: fhir_types.Reference | None = None
    date: FHIRDateTime | None = None
    reporter: fhir_types.Reference | None = None
    period: fhir_types.Period
    improvementNotation: fhir_types.CodeableConcept | None = None
    group: Annotated[list[MeasureReportGroup], Field(min_length=1)] | None = None
    evaluatedResource: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class Media(DomainResourceModel):
    resourceType: Literal['Media']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['completed', 'entered-in-error', 'in-progress', 'not-done', 'on-hold', 'preparation', 'stopped', 'unknown']
    type: fhir_types.CodeableConcept | None = None
    modality: fhir_types.CodeableConcept | None = None
    view: fhir_types.CodeableConcept | None = None
    subject: fhir_types.Reference | None = None
    encounter: fhir_types.Reference | None = None
    createdDateTime: FHIRDateTime | None = None
    createdPeriod: fhir_types.Period | None = None
    issued: FHIRInstant | None = None
    operator: fhir_types.Reference | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    bodySite: fhir_types.CodeableConcept | None = None
    deviceName: FHIRString | None = None
    device: fhir_types.Reference | None = None
    height: FHIRPositiveInt | None = None
    width: FHIRPositiveInt | None = None
    frames: FHIRPositiveInt | None = None
    duration: FHIRDecimal | None = None
    content: fhir_types.Attachment
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Media':
        _present = sum(1 for _f in ('createdDateTime', 'createdPeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('created[x] allows at most one value')
        return self

class MedicationIngredient(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemCodeableConcept: fhir_types.CodeableConcept | None = None
    itemReference: fhir_types.Reference | None = None
    isActive: StrictBool | None = None
    strength: fhir_types.Ratio | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationIngredient':
        _present = sum(1 for _f in ('itemCodeableConcept', 'itemReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('item[x] requires exactly one value')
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
    manufacturer: fhir_types.Reference | None = None
    form: fhir_types.CodeableConcept | None = None
    amount: fhir_types.Ratio | None = None
    ingredient: Annotated[list[MedicationIngredient], Field(min_length=1)] | None = None
    batch: MedicationBatch | None = None

class MedicationAdministrationPerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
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
    instantiates: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['completed', 'entered-in-error', 'in-progress', 'not-done', 'on-hold', 'stopped', 'unknown']
    statusReason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept | None = None
    medicationCodeableConcept: fhir_types.CodeableConcept | None = None
    medicationReference: fhir_types.Reference | None = None
    subject: fhir_types.Reference
    context: fhir_types.Reference | None = None
    supportingInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    effectiveDateTime: FHIRDateTime | None = None
    effectivePeriod: fhir_types.Period | None = None
    performer: Annotated[list[MedicationAdministrationPerformer], Field(min_length=1)] | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    request: fhir_types.Reference | None = None
    device: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    dosage: MedicationAdministrationDosage | None = None
    eventHistory: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationAdministration':
        _present = sum(1 for _f in ('medicationCodeableConcept', 'medicationReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('medication[x] requires exactly one value')
        _present = sum(1 for _f in ('effectiveDateTime', 'effectivePeriod',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('effective[x] requires exactly one value')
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
    responsibleParty: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class MedicationDispense(DomainResourceModel):
    resourceType: Literal['MedicationDispense']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['cancelled', 'completed', 'declined', 'entered-in-error', 'in-progress', 'on-hold', 'preparation', 'stopped', 'unknown']
    statusReasonCodeableConcept: fhir_types.CodeableConcept | None = None
    statusReasonReference: fhir_types.Reference | None = None
    category: fhir_types.CodeableConcept | None = None
    medicationCodeableConcept: fhir_types.CodeableConcept | None = None
    medicationReference: fhir_types.Reference | None = None
    subject: fhir_types.Reference | None = None
    context: fhir_types.Reference | None = None
    supportingInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    performer: Annotated[list[MedicationDispensePerformer], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    authorizingPrescription: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    daysSupply: fhir_types.SimpleQuantity | None = None
    whenPrepared: FHIRDateTime | None = None
    whenHandedOver: FHIRDateTime | None = None
    destination: fhir_types.Reference | None = None
    receiver: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    dosageInstruction: Annotated[list[fhir_types.Dosage], Field(min_length=1)] | None = None
    substitution: MedicationDispenseSubstitution | None = None
    detectedIssue: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    eventHistory: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationDispense':
        _present = sum(1 for _f in ('statusReasonCodeableConcept', 'statusReasonReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('statusReason[x] allows at most one value')
        _present = sum(1 for _f in ('medicationCodeableConcept', 'medicationReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('medication[x] requires exactly one value')
        return self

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
class MedicationKnowledgeIngredient(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    itemCodeableConcept: fhir_types.CodeableConcept | None = None
    itemReference: fhir_types.Reference | None = None
    isActive: StrictBool | None = None
    strength: fhir_types.Ratio | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationKnowledgeIngredient':
        _present = sum(1 for _f in ('itemCodeableConcept', 'itemReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('item[x] requires exactly one value')
        return self
class MedicationKnowledgeCost(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    source: FHIRString | None = None
    cost: fhir_types.Money
class MedicationKnowledgeMonitoringProgram(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    name: FHIRString | None = None
class MedicationKnowledgeAdministrationGuidelinesDosage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    dosage: Annotated[list[fhir_types.Dosage], Field(min_length=1)]
class MedicationKnowledgeAdministrationGuidelinesPatientCharacteristics(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    characteristicCodeableConcept: fhir_types.CodeableConcept | None = None
    characteristicQuantity: fhir_types.SimpleQuantity | None = None
    value: Annotated[list[FHIRString], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationKnowledgeAdministrationGuidelinesPatientCharacteristics':
        _present = sum(1 for _f in ('characteristicCodeableConcept', 'characteristicQuantity',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('characteristic[x] requires exactly one value')
        return self
class MedicationKnowledgeAdministrationGuidelines(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    dosage: Annotated[list[MedicationKnowledgeAdministrationGuidelinesDosage], Field(min_length=1)] | None = None
    indicationCodeableConcept: fhir_types.CodeableConcept | None = None
    indicationReference: fhir_types.Reference | None = None
    patientCharacteristics: Annotated[list[MedicationKnowledgeAdministrationGuidelinesPatientCharacteristics], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationKnowledgeAdministrationGuidelines':
        _present = sum(1 for _f in ('indicationCodeableConcept', 'indicationReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('indication[x] allows at most one value')
        return self
class MedicationKnowledgeMedicineClassification(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    classification: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
class MedicationKnowledgePackaging(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    quantity: fhir_types.SimpleQuantity | None = None
class MedicationKnowledgeDrugCharacteristic(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    valueCodeableConcept: fhir_types.CodeableConcept | None = None
    valueString: FHIRString | None = None
    valueQuantity: fhir_types.SimpleQuantity | None = None
    valueBase64Binary: StrictStr | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationKnowledgeDrugCharacteristic':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueString', 'valueQuantity', 'valueBase64Binary',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class MedicationKnowledgeRegulatorySubstitution(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept
    allowed: StrictBool
class MedicationKnowledgeRegulatorySchedule(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    schedule: fhir_types.CodeableConcept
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
    schedule: Annotated[list[MedicationKnowledgeRegulatorySchedule], Field(min_length=1)] | None = None
    maxDispense: MedicationKnowledgeRegulatoryMaxDispense | None = None
class MedicationKnowledgeKinetics(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    areaUnderCurve: Annotated[list[fhir_types.SimpleQuantity], Field(min_length=1)] | None = None
    lethalDose50: Annotated[list[fhir_types.SimpleQuantity], Field(min_length=1)] | None = None
    halfLifePeriod: fhir_types.Duration | None = None
class MedicationKnowledge(DomainResourceModel):
    resourceType: Literal['MedicationKnowledge']
    code: fhir_types.CodeableConcept | None = None
    status: Literal['active', 'entered-in-error', 'inactive'] | None = None
    manufacturer: fhir_types.Reference | None = None
    doseForm: fhir_types.CodeableConcept | None = None
    amount: fhir_types.SimpleQuantity | None = None
    synonym: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    relatedMedicationKnowledge: Annotated[list[MedicationKnowledgeRelatedMedicationKnowledge], Field(min_length=1)] | None = None
    associatedMedication: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    productType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    monograph: Annotated[list[MedicationKnowledgeMonograph], Field(min_length=1)] | None = None
    ingredient: Annotated[list[MedicationKnowledgeIngredient], Field(min_length=1)] | None = None
    preparationInstruction: StrictStr | None = None
    intendedRoute: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    cost: Annotated[list[MedicationKnowledgeCost], Field(min_length=1)] | None = None
    monitoringProgram: Annotated[list[MedicationKnowledgeMonitoringProgram], Field(min_length=1)] | None = None
    administrationGuidelines: Annotated[list[MedicationKnowledgeAdministrationGuidelines], Field(min_length=1)] | None = None
    medicineClassification: Annotated[list[MedicationKnowledgeMedicineClassification], Field(min_length=1)] | None = None
    packaging: MedicationKnowledgePackaging | None = None
    drugCharacteristic: Annotated[list[MedicationKnowledgeDrugCharacteristic], Field(min_length=1)] | None = None
    contraindication: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    regulatory: Annotated[list[MedicationKnowledgeRegulatory], Field(min_length=1)] | None = None
    kinetics: Annotated[list[MedicationKnowledgeKinetics], Field(min_length=1)] | None = None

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
    performer: fhir_types.Reference | None = None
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
    status: Literal['active', 'cancelled', 'completed', 'draft', 'entered-in-error', 'on-hold', 'stopped', 'unknown']
    statusReason: fhir_types.CodeableConcept | None = None
    intent: Literal['filler-order', 'instance-order', 'option', 'order', 'original-order', 'plan', 'proposal', 'reflex-order']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    doNotPerform: StrictBool | None = None
    reportedBoolean: StrictBool | None = None
    reportedReference: fhir_types.Reference | None = None
    medicationCodeableConcept: fhir_types.CodeableConcept | None = None
    medicationReference: fhir_types.Reference | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    supportingInformation: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    authoredOn: FHIRDateTime | None = None
    requester: fhir_types.Reference | None = None
    performer: fhir_types.Reference | None = None
    performerType: fhir_types.CodeableConcept | None = None
    recorder: fhir_types.Reference | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    instantiatesCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiatesUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    groupIdentifier: fhir_types.Identifier | None = None
    courseOfTherapyType: fhir_types.CodeableConcept | None = None
    insurance: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    dosageInstruction: Annotated[list[fhir_types.Dosage], Field(min_length=1)] | None = None
    dispenseRequest: MedicationRequestDispenseRequest | None = None
    substitution: MedicationRequestSubstitution | None = None
    priorPrescription: fhir_types.Reference | None = None
    detectedIssue: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    eventHistory: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationRequest':
        _present = sum(1 for _f in ('reportedBoolean', 'reportedReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('reported[x] allows at most one value')
        _present = sum(1 for _f in ('medicationCodeableConcept', 'medicationReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('medication[x] requires exactly one value')
        return self

class MedicationStatement(DomainResourceModel):
    resourceType: Literal['MedicationStatement']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['active', 'completed', 'entered-in-error', 'intended', 'not-taken', 'on-hold', 'stopped', 'unknown']
    statusReason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    category: fhir_types.CodeableConcept | None = None
    medicationCodeableConcept: fhir_types.CodeableConcept | None = None
    medicationReference: fhir_types.Reference | None = None
    subject: fhir_types.Reference
    context: fhir_types.Reference | None = None
    effectiveDateTime: FHIRDateTime | None = None
    effectivePeriod: fhir_types.Period | None = None
    dateAsserted: FHIRDateTime | None = None
    informationSource: fhir_types.Reference | None = None
    derivedFrom: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    dosage: Annotated[list[fhir_types.Dosage], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicationStatement':
        _present = sum(1 for _f in ('medicationCodeableConcept', 'medicationReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('medication[x] requires exactly one value')
        _present = sum(1 for _f in ('effectiveDateTime', 'effectivePeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('effective[x] allows at most one value')
        return self

class MedicinalProductDefinitionContact(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    contact: fhir_types.Reference
class MedicinalProductDefinitionNameNamePart(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    part: FHIRString
    type: fhir_types.CodeableConcept
class MedicinalProductDefinitionNameCountryLanguage(FHIRBaseModel):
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
    namePart: Annotated[list[MedicinalProductDefinitionNameNamePart], Field(min_length=1)] | None = None
    countryLanguage: Annotated[list[MedicinalProductDefinitionNameCountryLanguage], Field(min_length=1)] | None = None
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
    valueQuantity: fhir_types.Quantity | None = None
    valueDate: FHIRDate | None = None
    valueBoolean: StrictBool | None = None
    valueAttachment: fhir_types.Attachment | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MedicinalProductDefinitionCharacteristic':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueQuantity', 'valueDate', 'valueBoolean', 'valueAttachment',) if getattr(self, _f) is not None)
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
    base: StrictStr | None = None
    parent: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    eventCoding: fhir_types.Coding | None = None
    eventUri: StrictStr | None = None
    category: Literal['consequence', 'currency', 'notification'] | None = None
    focus: Annotated[list[MessageDefinitionFocus], Field(min_length=1)] | None = None
    responseRequired: Literal['always', 'never', 'on-error', 'on-success'] | None = None
    allowedResponse: Annotated[list[MessageDefinitionAllowedResponse], Field(min_length=1)] | None = None
    graph: Annotated[list[StrictStr], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MessageDefinition':
        _present = sum(1 for _f in ('eventCoding', 'eventUri',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('event[x] requires exactly one value')
        return self

class MessageHeaderDestination(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    target: fhir_types.Reference | None = None
    endpoint: StrictStr
    receiver: fhir_types.Reference | None = None
class MessageHeaderSource(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    software: FHIRString | None = None
    version: FHIRString | None = None
    contact: fhir_types.ContactPoint | None = None
    endpoint: StrictStr
class MessageHeaderResponse(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: FHIRId
    code: Literal['fatal-error', 'ok', 'transient-error']
    details: fhir_types.Reference | None = None
class MessageHeader(DomainResourceModel):
    resourceType: Literal['MessageHeader']
    eventCoding: fhir_types.Coding | None = None
    eventUri: StrictStr | None = None
    destination: Annotated[list[MessageHeaderDestination], Field(min_length=1)] | None = None
    sender: fhir_types.Reference | None = None
    enterer: fhir_types.Reference | None = None
    author: fhir_types.Reference | None = None
    source: MessageHeaderSource
    responsible: fhir_types.Reference | None = None
    reason: fhir_types.CodeableConcept | None = None
    response: MessageHeaderResponse | None = None
    focus: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    definition: StrictStr | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'MessageHeader':
        _present = sum(1 for _f in ('eventCoding', 'eventUri',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('event[x] requires exactly one value')
        return self

class MolecularSequenceReferenceSeq(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    chromosome: fhir_types.CodeableConcept | None = None
    genomeBuild: FHIRString | None = None
    orientation: Literal['antisense', 'sense'] | None = None
    referenceSeqId: fhir_types.CodeableConcept | None = None
    referenceSeqPointer: fhir_types.Reference | None = None
    referenceSeqString: FHIRString | None = None
    strand: Literal['crick', 'watson'] | None = None
    windowStart: FHIRInteger | None = None
    windowEnd: FHIRInteger | None = None
class MolecularSequenceVariant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    start: FHIRInteger | None = None
    end: FHIRInteger | None = None
    observedAllele: FHIRString | None = None
    referenceAllele: FHIRString | None = None
    cigar: FHIRString | None = None
    variantPointer: fhir_types.Reference | None = None
class MolecularSequenceQualityRoc(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    score: Annotated[list[FHIRInteger], Field(min_length=1)] | None = None
    numTP: Annotated[list[FHIRInteger], Field(min_length=1)] | None = None
    numFP: Annotated[list[FHIRInteger], Field(min_length=1)] | None = None
    numFN: Annotated[list[FHIRInteger], Field(min_length=1)] | None = None
    precision: Annotated[list[FHIRDecimal], Field(min_length=1)] | None = None
    sensitivity: Annotated[list[FHIRDecimal], Field(min_length=1)] | None = None
    fMeasure: Annotated[list[FHIRDecimal], Field(min_length=1)] | None = None
class MolecularSequenceQuality(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['indel', 'snp', 'unknown']
    standardSequence: fhir_types.CodeableConcept | None = None
    start: FHIRInteger | None = None
    end: FHIRInteger | None = None
    score: fhir_types.Quantity | None = None
    method: fhir_types.CodeableConcept | None = None
    truthTP: FHIRDecimal | None = None
    queryTP: FHIRDecimal | None = None
    truthFN: FHIRDecimal | None = None
    queryFP: FHIRDecimal | None = None
    gtFP: FHIRDecimal | None = None
    precision: FHIRDecimal | None = None
    recall: FHIRDecimal | None = None
    fScore: FHIRDecimal | None = None
    roc: MolecularSequenceQualityRoc | None = None
class MolecularSequenceRepository(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['directlink', 'login', 'oauth', 'openapi', 'other']
    url: StrictStr | None = None
    name: FHIRString | None = None
    datasetId: FHIRString | None = None
    variantsetId: FHIRString | None = None
    readsetId: FHIRString | None = None
class MolecularSequenceStructureVariantOuter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    start: FHIRInteger | None = None
    end: FHIRInteger | None = None
class MolecularSequenceStructureVariantInner(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    start: FHIRInteger | None = None
    end: FHIRInteger | None = None
class MolecularSequenceStructureVariant(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    variantType: fhir_types.CodeableConcept | None = None
    exact: StrictBool | None = None
    length: FHIRInteger | None = None
    outer: MolecularSequenceStructureVariantOuter | None = None
    inner: MolecularSequenceStructureVariantInner | None = None
class MolecularSequence(DomainResourceModel):
    resourceType: Literal['MolecularSequence']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    type: Literal['aa', 'dna', 'rna'] | None = None
    coordinateSystem: FHIRInteger
    patient: fhir_types.Reference | None = None
    specimen: fhir_types.Reference | None = None
    device: fhir_types.Reference | None = None
    performer: fhir_types.Reference | None = None
    quantity: fhir_types.Quantity | None = None
    referenceSeq: MolecularSequenceReferenceSeq | None = None
    variant: Annotated[list[MolecularSequenceVariant], Field(min_length=1)] | None = None
    observedSeq: FHIRString | None = None
    quality: Annotated[list[MolecularSequenceQuality], Field(min_length=1)] | None = None
    readCoverage: FHIRInteger | None = None
    repository: Annotated[list[MolecularSequenceRepository], Field(min_length=1)] | None = None
    pointer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    structureVariant: Annotated[list[MolecularSequenceStructureVariant], Field(min_length=1)] | None = None

class NamingSystemUniqueId(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['oid', 'other', 'uri', 'uuid']
    value: FHIRString
    preferred: StrictBool | None = None
    comment: FHIRString | None = None
    period: fhir_types.Period | None = None
class NamingSystem(DomainResourceModel):
    resourceType: Literal['NamingSystem']
    name: FHIRString
    status: Literal['active', 'draft', 'retired', 'unknown']
    kind: Literal['codesystem', 'identifier', 'root']
    date: FHIRDateTime
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    responsible: FHIRString | None = None
    type: fhir_types.CodeableConcept | None = None
    description: StrictStr | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    usage: FHIRString | None = None
    uniqueId: Annotated[list[NamingSystemUniqueId], Field(min_length=1)]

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
    schedule: Annotated[list[fhir_types.Timing], Field(min_length=1)] | None = None
    nutrient: Annotated[list[NutritionOrderOralDietNutrient], Field(min_length=1)] | None = None
    texture: Annotated[list[NutritionOrderOralDietTexture], Field(min_length=1)] | None = None
    fluidConsistencyType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    instruction: FHIRString | None = None
class NutritionOrderSupplement(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    productName: FHIRString | None = None
    schedule: Annotated[list[fhir_types.Timing], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    instruction: FHIRString | None = None
class NutritionOrderEnteralFormulaAdministration(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    schedule: fhir_types.Timing | None = None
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
    baseFormulaType: fhir_types.CodeableConcept | None = None
    baseFormulaProductName: FHIRString | None = None
    additiveType: fhir_types.CodeableConcept | None = None
    additiveProductName: FHIRString | None = None
    caloricDensity: fhir_types.SimpleQuantity | None = None
    routeofAdministration: fhir_types.CodeableConcept | None = None
    administration: Annotated[list[NutritionOrderEnteralFormulaAdministration], Field(min_length=1)] | None = None
    maxVolumeToDeliver: fhir_types.SimpleQuantity | None = None
    administrationInstruction: FHIRString | None = None
class NutritionOrder(DomainResourceModel):
    resourceType: Literal['NutritionOrder']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    instantiatesCanonical: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiatesUri: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    instantiates: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    status: Literal['active', 'completed', 'draft', 'entered-in-error', 'on-hold', 'revoked', 'unknown']
    intent: Literal['directive', 'filler-order', 'instance-order', 'option', 'order', 'original-order', 'plan', 'proposal', 'reflex-order']
    patient: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    dateTime: FHIRDateTime
    orderer: fhir_types.Reference | None = None
    allergyIntolerance: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    foodPreferenceModifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    excludeFoodModifier: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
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
class NutritionProductProductCharacteristic(FHIRBaseModel):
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
    def _check_choices(self) -> 'NutritionProductProductCharacteristic':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueString', 'valueQuantity', 'valueBase64Binary', 'valueAttachment', 'valueBoolean',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class NutritionProductInstance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    quantity: fhir_types.SimpleQuantity | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    lotNumber: FHIRString | None = None
    expiry: FHIRDateTime | None = None
    useBy: FHIRDateTime | None = None
class NutritionProduct(DomainResourceModel):
    resourceType: Literal['NutritionProduct']
    status: Literal['active', 'entered-in-error', 'inactive']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    manufacturer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    nutrient: Annotated[list[NutritionProductNutrient], Field(min_length=1)] | None = None
    ingredient: Annotated[list[NutritionProductIngredient], Field(min_length=1)] | None = None
    knownAllergen: Annotated[list[fhir_types.CodeableReference], Field(min_length=1)] | None = None
    productCharacteristic: Annotated[list[NutritionProductProductCharacteristic], Field(min_length=1)] | None = None
    instance: NutritionProductInstance | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None

class ObservationReferenceRange(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    low: fhir_types.SimpleQuantity | None = None
    high: fhir_types.SimpleQuantity | None = None
    type: fhir_types.CodeableConcept | None = None
    appliesTo: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    age: fhir_types.Range | None = None
    text: FHIRString | None = None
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
    dataAbsentReason: fhir_types.CodeableConcept | None = None
    interpretation: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    referenceRange: Annotated[list[ObservationReferenceRange], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ObservationComponent':
        _present = sum(1 for _f in ('valueQuantity', 'valueCodeableConcept', 'valueString', 'valueBoolean', 'valueInteger', 'valueRange', 'valueRatio', 'valueSampledData', 'valueTime', 'valueDateTime', 'valuePeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class Observation(DomainResourceModel):
    resourceType: Literal['Observation']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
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
    dataAbsentReason: fhir_types.CodeableConcept | None = None
    interpretation: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    bodySite: fhir_types.CodeableConcept | None = None
    method: fhir_types.CodeableConcept | None = None
    specimen: fhir_types.Reference | None = None
    device: fhir_types.Reference | None = None
    referenceRange: Annotated[list[ObservationReferenceRange], Field(min_length=1)] | None = None
    hasMember: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    derivedFrom: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    component: Annotated[list[ObservationComponent], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Observation':
        _present = sum(1 for _f in ('effectiveDateTime', 'effectivePeriod', 'effectiveTiming', 'effectiveInstant',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('effective[x] allows at most one value')
        _present = sum(1 for _f in ('valueQuantity', 'valueCodeableConcept', 'valueString', 'valueBoolean', 'valueInteger', 'valueRange', 'valueRatio', 'valueSampledData', 'valueTime', 'valueDateTime', 'valuePeriod',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self

class ObservationDefinitionQuantitativeDetails(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    customaryUnit: fhir_types.CodeableConcept | None = None
    unit: fhir_types.CodeableConcept | None = None
    conversionFactor: FHIRDecimal | None = None
    decimalPrecision: FHIRInteger | None = None
class ObservationDefinitionQualifiedInterval(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    category: Literal['absolute', 'critical', 'reference'] | None = None
    range: fhir_types.Range | None = None
    context: fhir_types.CodeableConcept | None = None
    appliesTo: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    gender: Literal['female', 'male', 'other', 'unknown'] | None = None
    age: fhir_types.Range | None = None
    gestationalAge: fhir_types.Range | None = None
    condition: FHIRString | None = None
class ObservationDefinition(DomainResourceModel):
    resourceType: Literal['ObservationDefinition']
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    permittedDataType: Annotated[list[Literal['CodeableConcept', 'Period', 'Quantity', 'Range', 'Ratio', 'SampledData', 'boolean', 'dateTime', 'integer', 'string', 'time']], Field(min_length=1)] | None = None
    multipleResultsAllowed: StrictBool | None = None
    method: fhir_types.CodeableConcept | None = None
    preferredReportName: FHIRString | None = None
    quantitativeDetails: ObservationDefinitionQuantitativeDetails | None = None
    qualifiedInterval: Annotated[list[ObservationDefinitionQualifiedInterval], Field(min_length=1)] | None = None
    validCodedValueSet: fhir_types.Reference | None = None
    normalCodedValueSet: fhir_types.Reference | None = None
    abnormalCodedValueSet: fhir_types.Reference | None = None
    criticalCodedValueSet: fhir_types.Reference | None = None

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
    min: FHIRInteger
    max: FHIRString
    documentation: FHIRString | None = None
    type: FHIRCode | None = None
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
    version: FHIRString | None = None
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

class OperationOutcomeIssue(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    severity: Literal['error', 'fatal', 'information', 'warning']
    code: Literal['business-rule', 'code-invalid', 'conflict', 'deleted', 'duplicate', 'exception', 'expired', 'extension', 'forbidden', 'incomplete', 'informational', 'invalid', 'invariant', 'lock-error', 'login', 'multiple-matches', 'no-store', 'not-found', 'not-supported', 'processing', 'required', 'security', 'structure', 'suppressed', 'throttled', 'timeout', 'too-costly', 'too-long', 'transient', 'unknown', 'value']
    details: fhir_types.CodeableConcept | None = None
    diagnostics: FHIRString | None = None
    location: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    expression: Annotated[list[FHIRString], Field(min_length=1)] | None = None
class OperationOutcome(DomainResourceModel):
    resourceType: Literal['OperationOutcome']
    issue: Annotated[list[OperationOutcomeIssue], Field(min_length=1)]

class OrganizationContact(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    purpose: fhir_types.CodeableConcept | None = None
    name: fhir_types.HumanName | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    address: fhir_types.Address | None = None
class Organization(DomainResourceModel):
    resourceType: Literal['Organization']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    type: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    alias: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    address: Annotated[list[fhir_types.Address], Field(min_length=1)] | None = None
    partOf: fhir_types.Reference | None = None
    contact: Annotated[list[OrganizationContact], Field(min_length=1)] | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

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
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class PackagedProductDefinitionLegalStatusOfSupply(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept | None = None
    jurisdiction: fhir_types.CodeableConcept | None = None
class PackagedProductDefinitionPackageShelfLifeStorage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    periodDuration: fhir_types.Duration | None = None
    periodString: FHIRString | None = None
    specialPrecautionsForStorage: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'PackagedProductDefinitionPackageShelfLifeStorage':
        _present = sum(1 for _f in ('periodDuration', 'periodString',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('period[x] allows at most one value')
        return self
class PackagedProductDefinitionPackageProperty(FHIRBaseModel):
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
    def _check_choices(self) -> 'PackagedProductDefinitionPackageProperty':
        _present = sum(1 for _f in ('valueCodeableConcept', 'valueQuantity', 'valueDate', 'valueBoolean', 'valueAttachment',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
        return self
class PackagedProductDefinitionPackageContainedItem(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    item: fhir_types.CodeableReference
    amount: fhir_types.Quantity | None = None
class PackagedProductDefinitionPackage(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    quantity: FHIRInteger | None = None
    material: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    alternateMaterial: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    shelfLifeStorage: Annotated[list[PackagedProductDefinitionPackageShelfLifeStorage], Field(min_length=1)] | None = None
    manufacturer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    property: Annotated[list[PackagedProductDefinitionPackageProperty], Field(min_length=1)] | None = None
    containedItem: Annotated[list[PackagedProductDefinitionPackageContainedItem], Field(min_length=1)] | None = None
    package: Annotated[list[PackagedProductDefinitionPackage], Field(min_length=1)] | None = None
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
    characteristic: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    copackagedIndicator: StrictBool | None = None
    manufacturer: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    package: PackagedProductDefinitionPackage | None = None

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
    valueReference: fhir_types.Reference | None = None
    valueSampledData: fhir_types.SampledData | None = None
    valueSignature: fhir_types.Signature | None = None
    valueTiming: fhir_types.Timing | None = None
    valueContactDetail: fhir_types.ContactDetail | None = None
    valueContributor: fhir_types.Contributor | None = None
    valueDataRequirement: fhir_types.DataRequirement | None = None
    valueExpression: fhir_types.Expression | None = None
    valueParameterDefinition: fhir_types.ParameterDefinition | None = None
    valueRelatedArtifact: fhir_types.RelatedArtifact | None = None
    valueTriggerDefinition: fhir_types.TriggerDefinition | None = None
    valueUsageContext: fhir_types.UsageContext | None = None
    valueDosage: fhir_types.Dosage | None = None
    valueMeta: fhir_types.Meta | None = None
    resource: dict[str, Any] | None = None
    part: Annotated[list[ParametersParameter], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ParametersParameter':
        _present = sum(1 for _f in ('valueBase64Binary', 'valueBoolean', 'valueCanonical', 'valueCode', 'valueDate', 'valueDateTime', 'valueDecimal', 'valueId', 'valueInstant', 'valueInteger', 'valueMarkdown', 'valueOid', 'valuePositiveInt', 'valueString', 'valueTime', 'valueUnsignedInt', 'valueUri', 'valueUrl', 'valueUuid', 'valueAddress', 'valueAge', 'valueAnnotation', 'valueAttachment', 'valueCodeableConcept', 'valueCoding', 'valueContactPoint', 'valueCount', 'valueDistance', 'valueDuration', 'valueHumanName', 'valueIdentifier', 'valueMoney', 'valuePeriod', 'valueQuantity', 'valueRange', 'valueRatio', 'valueReference', 'valueSampledData', 'valueSignature', 'valueTiming', 'valueContactDetail', 'valueContributor', 'valueDataRequirement', 'valueExpression', 'valueParameterDefinition', 'valueRelatedArtifact', 'valueTriggerDefinition', 'valueUsageContext', 'valueDosage', 'valueMeta',) if getattr(self, _f) is not None)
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
    provider: fhir_types.Reference | None = None
    payment: fhir_types.Reference
    paymentDate: FHIRDate | None = None
    payee: fhir_types.Reference | None = None
    recipient: fhir_types.Reference
    amount: fhir_types.Money
    paymentStatus: fhir_types.CodeableConcept | None = None

class PaymentReconciliationDetail(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: fhir_types.Identifier | None = None
    predecessor: fhir_types.Identifier | None = None
    type: fhir_types.CodeableConcept
    request: fhir_types.Reference | None = None
    submitter: fhir_types.Reference | None = None
    response: fhir_types.Reference | None = None
    date: FHIRDate | None = None
    responsible: fhir_types.Reference | None = None
    payee: fhir_types.Reference | None = None
    amount: fhir_types.Money | None = None
class PaymentReconciliationProcessNote(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['display', 'print', 'printoper'] | None = None
    text: FHIRString | None = None
class PaymentReconciliation(DomainResourceModel):
    resourceType: Literal['PaymentReconciliation']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['active', 'cancelled', 'draft', 'entered-in-error']
    period: fhir_types.Period | None = None
    created: FHIRDateTime
    paymentIssuer: fhir_types.Reference | None = None
    request: fhir_types.Reference | None = None
    requestor: fhir_types.Reference | None = None
    outcome: Literal['complete', 'error', 'partial', 'queued'] | None = None
    disposition: FHIRString | None = None
    paymentDate: FHIRDate
    paymentAmount: fhir_types.Money
    paymentIdentifier: fhir_types.Identifier | None = None
    detail: Annotated[list[PaymentReconciliationDetail], Field(min_length=1)] | None = None
    formCode: fhir_types.CodeableConcept | None = None
    processNote: Annotated[list[PaymentReconciliationProcessNote], Field(min_length=1)] | None = None

class PersonLink(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    target: fhir_types.Reference
    assurance: Literal['level1', 'level2', 'level3', 'level4'] | None = None
class Person(DomainResourceModel):
    resourceType: Literal['Person']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    name: Annotated[list[fhir_types.HumanName], Field(min_length=1)] | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    gender: Literal['female', 'male', 'other', 'unknown'] | None = None
    birthDate: FHIRDate | None = None
    address: Annotated[list[fhir_types.Address], Field(min_length=1)] | None = None
    photo: fhir_types.Attachment | None = None
    managingOrganization: fhir_types.Reference | None = None
    active: StrictBool | None = None
    link: Annotated[list[PersonLink], Field(min_length=1)] | None = None

class PlanDefinitionGoalTarget(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    measure: fhir_types.CodeableConcept | None = None
    detailQuantity: fhir_types.Quantity | None = None
    detailRange: fhir_types.Range | None = None
    detailCodeableConcept: fhir_types.CodeableConcept | None = None
    due: fhir_types.Duration | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'PlanDefinitionGoalTarget':
        _present = sum(1 for _f in ('detailQuantity', 'detailRange', 'detailCodeableConcept',) if getattr(self, _f) is not None)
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
class PlanDefinitionActionCondition(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    kind: Literal['applicability', 'start', 'stop']
    expression: fhir_types.Expression | None = None
class PlanDefinitionActionRelatedAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    actionId: FHIRId
    relationship: Literal['after', 'after-end', 'after-start', 'before', 'before-end', 'before-start', 'concurrent', 'concurrent-with-end', 'concurrent-with-start']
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
    type: Literal['device', 'patient', 'practitioner', 'related-person']
    role: fhir_types.CodeableConcept | None = None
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
    prefix: FHIRString | None = None
    title: FHIRString | None = None
    description: FHIRString | None = None
    textEquivalent: FHIRString | None = None
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    code: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    documentation: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    goalId: Annotated[list[FHIRId], Field(min_length=1)] | None = None
    subjectCodeableConcept: fhir_types.CodeableConcept | None = None
    subjectReference: fhir_types.Reference | None = None
    subjectCanonical: StrictStr | None = None
    trigger: Annotated[list[fhir_types.TriggerDefinition], Field(min_length=1)] | None = None
    condition: Annotated[list[PlanDefinitionActionCondition], Field(min_length=1)] | None = None
    input: Annotated[list[fhir_types.DataRequirement], Field(min_length=1)] | None = None
    output: Annotated[list[fhir_types.DataRequirement], Field(min_length=1)] | None = None
    relatedAction: Annotated[list[PlanDefinitionActionRelatedAction], Field(min_length=1)] | None = None
    timingDateTime: FHIRDateTime | None = None
    timingAge: fhir_types.Age | None = None
    timingPeriod: fhir_types.Period | None = None
    timingDuration: fhir_types.Duration | None = None
    timingRange: fhir_types.Range | None = None
    timingTiming: fhir_types.Timing | None = None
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
        _present = sum(1 for _f in ('timingDateTime', 'timingAge', 'timingPeriod', 'timingDuration', 'timingRange', 'timingTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('timing[x] allows at most one value')
        _present = sum(1 for _f in ('definitionCanonical', 'definitionUri',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('definition[x] allows at most one value')
        return self
class PlanDefinition(DomainResourceModel):
    resourceType: Literal['PlanDefinition']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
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
    usage: FHIRString | None = None
    copyright: StrictStr | None = None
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
    action: Annotated[list[PlanDefinitionAction], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'PlanDefinition':
        _present = sum(1 for _f in ('subjectCodeableConcept', 'subjectReference', 'subjectCanonical',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('subject[x] allows at most one value')
        return self

class PractitionerQualification(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    period: fhir_types.Period | None = None
    issuer: fhir_types.Reference | None = None
class Practitioner(DomainResourceModel):
    resourceType: Literal['Practitioner']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    active: StrictBool | None = None
    name: Annotated[list[fhir_types.HumanName], Field(min_length=1)] | None = None
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    address: Annotated[list[fhir_types.Address], Field(min_length=1)] | None = None
    gender: Literal['female', 'male', 'other', 'unknown'] | None = None
    birthDate: FHIRDate | None = None
    photo: Annotated[list[fhir_types.Attachment], Field(min_length=1)] | None = None
    qualification: Annotated[list[PractitionerQualification], Field(min_length=1)] | None = None
    communication: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None

class PractitionerRoleAvailableTime(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    daysOfWeek: Annotated[list[Literal['fri', 'mon', 'sat', 'sun', 'thu', 'tue', 'wed']], Field(min_length=1)] | None = None
    allDay: StrictBool | None = None
    availableStartTime: FHIRTime | None = None
    availableEndTime: FHIRTime | None = None
class PractitionerRoleNotAvailable(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    description: FHIRString
    during: fhir_types.Period | None = None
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
    telecom: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    availableTime: Annotated[list[PractitionerRoleAvailableTime], Field(min_length=1)] | None = None
    notAvailable: Annotated[list[PractitionerRoleNotAvailable], Field(min_length=1)] | None = None
    availabilityExceptions: FHIRString | None = None
    endpoint: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None

class ProcedurePerformer(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    function: fhir_types.CodeableConcept | None = None
    actor: fhir_types.Reference
    onBehalfOf: fhir_types.Reference | None = None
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
    category: fhir_types.CodeableConcept | None = None
    code: fhir_types.CodeableConcept | None = None
    subject: fhir_types.Reference
    encounter: fhir_types.Reference | None = None
    performedDateTime: FHIRDateTime | None = None
    performedPeriod: fhir_types.Period | None = None
    performedString: FHIRString | None = None
    performedAge: fhir_types.Age | None = None
    performedRange: fhir_types.Range | None = None
    recorder: fhir_types.Reference | None = None
    asserter: fhir_types.Reference | None = None
    performer: Annotated[list[ProcedurePerformer], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    bodySite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    outcome: fhir_types.CodeableConcept | None = None
    report: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    complication: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    complicationDetail: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    followUp: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    focalDevice: Annotated[list[ProcedureFocalDevice], Field(min_length=1)] | None = None
    usedReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    usedCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'Procedure':
        _present = sum(1 for _f in ('performedDateTime', 'performedPeriod', 'performedString', 'performedAge', 'performedRange',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('performed[x] allows at most one value')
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
    role: Literal['derivation', 'quotation', 'removal', 'revision', 'source']
    what: fhir_types.Reference
    agent: Annotated[list[ProvenanceAgent], Field(min_length=1)] | None = None
class Provenance(DomainResourceModel):
    resourceType: Literal['Provenance']
    target: Annotated[list[fhir_types.Reference], Field(min_length=1)]
    occurredPeriod: fhir_types.Period | None = None
    occurredDateTime: FHIRDateTime | None = None
    recorded: FHIRInstant
    policy: Annotated[list[StrictStr], Field(min_length=1)] | None = None
    location: fhir_types.Reference | None = None
    reason: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    activity: fhir_types.CodeableConcept | None = None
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
    type: Literal['attachment', 'boolean', 'choice', 'date', 'dateTime', 'decimal', 'display', 'group', 'integer', 'open-choice', 'quantity', 'question', 'reference', 'string', 'text', 'time', 'url']
    enableWhen: Annotated[list[QuestionnaireItemEnableWhen], Field(min_length=1)] | None = None
    enableBehavior: Literal['all', 'any'] | None = None
    required: StrictBool | None = None
    repeats: StrictBool | None = None
    readOnly: StrictBool | None = None
    maxLength: FHIRInteger | None = None
    answerValueSet: StrictStr | None = None
    answerOption: Annotated[list[QuestionnaireItemAnswerOption], Field(min_length=1)] | None = None
    initial: Annotated[list[QuestionnaireItemInitial], Field(min_length=1)] | None = None
    item: Annotated[list[QuestionnaireItem], Field(min_length=1)] | None = None
class Questionnaire(DomainResourceModel):
    resourceType: Literal['Questionnaire']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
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
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    code: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    item: Annotated[list[QuestionnaireItem], Field(min_length=1)] | None = None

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
    valueQuantity: fhir_types.Quantity | None = None
    valueReference: fhir_types.Reference | None = None
    item: Annotated[list[QuestionnaireResponseItem], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'QuestionnaireResponseItemAnswer':
        _present = sum(1 for _f in ('valueBoolean', 'valueDecimal', 'valueInteger', 'valueDate', 'valueDateTime', 'valueTime', 'valueString', 'valueUri', 'valueAttachment', 'valueCoding', 'valueQuantity', 'valueReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('value[x] allows at most one value')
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
    identifier: fhir_types.Identifier | None = None
    basedOn: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    questionnaire: StrictStr | None = None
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
    indication: fhir_types.CodeableReference | None = None
    intendedUse: fhir_types.CodeableConcept | None = None
    basis: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    holder: fhir_types.Reference | None = None
    regulator: fhir_types.Reference | None = None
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

class RequestGroupActionCondition(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    kind: Literal['applicability', 'start', 'stop']
    expression: fhir_types.Expression | None = None
class RequestGroupActionRelatedAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    actionId: FHIRId
    relationship: Literal['after', 'after-end', 'after-start', 'before', 'before-end', 'before-start', 'concurrent', 'concurrent-with-end', 'concurrent-with-start']
    offsetDuration: fhir_types.Duration | None = None
    offsetRange: fhir_types.Range | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'RequestGroupActionRelatedAction':
        _present = sum(1 for _f in ('offsetDuration', 'offsetRange',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('offset[x] allows at most one value')
        return self
class RequestGroupAction(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    prefix: FHIRString | None = None
    title: FHIRString | None = None
    description: FHIRString | None = None
    textEquivalent: FHIRString | None = None
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    code: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    documentation: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    condition: Annotated[list[RequestGroupActionCondition], Field(min_length=1)] | None = None
    relatedAction: Annotated[list[RequestGroupActionRelatedAction], Field(min_length=1)] | None = None
    timingDateTime: FHIRDateTime | None = None
    timingAge: fhir_types.Age | None = None
    timingPeriod: fhir_types.Period | None = None
    timingDuration: fhir_types.Duration | None = None
    timingRange: fhir_types.Range | None = None
    timingTiming: fhir_types.Timing | None = None
    participant: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    type: fhir_types.CodeableConcept | None = None
    groupingBehavior: Literal['logical-group', 'sentence-group', 'visual-group'] | None = None
    selectionBehavior: Literal['all', 'all-or-none', 'any', 'at-most-one', 'exactly-one', 'one-or-more'] | None = None
    requiredBehavior: Literal['could', 'must', 'must-unless-documented'] | None = None
    precheckBehavior: Literal['no', 'yes'] | None = None
    cardinalityBehavior: Literal['multiple', 'single'] | None = None
    resource: fhir_types.Reference | None = None
    action: Annotated[list[RequestGroupAction], Field(min_length=1)] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'RequestGroupAction':
        _present = sum(1 for _f in ('timingDateTime', 'timingAge', 'timingPeriod', 'timingDuration', 'timingRange', 'timingTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('timing[x] allows at most one value')
        return self
class RequestGroup(DomainResourceModel):
    resourceType: Literal['RequestGroup']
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
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    action: Annotated[list[RequestGroupAction], Field(min_length=1)] | None = None

class ResearchDefinition(DomainResourceModel):
    resourceType: Literal['ResearchDefinition']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    shortTitle: FHIRString | None = None
    subtitle: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    subjectCodeableConcept: fhir_types.CodeableConcept | None = None
    subjectReference: fhir_types.Reference | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    comment: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    usage: FHIRString | None = None
    copyright: StrictStr | None = None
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
    population: fhir_types.Reference
    exposure: fhir_types.Reference | None = None
    exposureAlternative: fhir_types.Reference | None = None
    outcome: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ResearchDefinition':
        _present = sum(1 for _f in ('subjectCodeableConcept', 'subjectReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('subject[x] allows at most one value')
        return self

class ResearchElementDefinitionCharacteristic(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    definitionCodeableConcept: fhir_types.CodeableConcept | None = None
    definitionCanonical: StrictStr | None = None
    definitionExpression: fhir_types.Expression | None = None
    definitionDataRequirement: fhir_types.DataRequirement | None = None
    usageContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    exclude: StrictBool | None = None
    unitOfMeasure: fhir_types.CodeableConcept | None = None
    studyEffectiveDescription: FHIRString | None = None
    studyEffectiveDateTime: FHIRDateTime | None = None
    studyEffectivePeriod: fhir_types.Period | None = None
    studyEffectiveDuration: fhir_types.Duration | None = None
    studyEffectiveTiming: fhir_types.Timing | None = None
    studyEffectiveTimeFromStart: fhir_types.Duration | None = None
    studyEffectiveGroupMeasure: Literal['mean', 'mean-of-mean', 'mean-of-median', 'median', 'median-of-mean', 'median-of-median'] | None = None
    participantEffectiveDescription: FHIRString | None = None
    participantEffectiveDateTime: FHIRDateTime | None = None
    participantEffectivePeriod: fhir_types.Period | None = None
    participantEffectiveDuration: fhir_types.Duration | None = None
    participantEffectiveTiming: fhir_types.Timing | None = None
    participantEffectiveTimeFromStart: fhir_types.Duration | None = None
    participantEffectiveGroupMeasure: Literal['mean', 'mean-of-mean', 'mean-of-median', 'median', 'median-of-mean', 'median-of-median'] | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'ResearchElementDefinitionCharacteristic':
        _present = sum(1 for _f in ('definitionCodeableConcept', 'definitionCanonical', 'definitionExpression', 'definitionDataRequirement',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('definition[x] requires exactly one value')
        _present = sum(1 for _f in ('studyEffectiveDateTime', 'studyEffectivePeriod', 'studyEffectiveDuration', 'studyEffectiveTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('studyEffective[x] allows at most one value')
        _present = sum(1 for _f in ('participantEffectiveDateTime', 'participantEffectivePeriod', 'participantEffectiveDuration', 'participantEffectiveTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('participantEffective[x] allows at most one value')
        return self
class ResearchElementDefinition(DomainResourceModel):
    resourceType: Literal['ResearchElementDefinition']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
    name: FHIRString | None = None
    title: FHIRString | None = None
    shortTitle: FHIRString | None = None
    subtitle: FHIRString | None = None
    status: Literal['active', 'draft', 'retired', 'unknown']
    experimental: StrictBool | None = None
    subjectCodeableConcept: fhir_types.CodeableConcept | None = None
    subjectReference: fhir_types.Reference | None = None
    date: FHIRDateTime | None = None
    publisher: FHIRString | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    comment: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    useContext: Annotated[list[fhir_types.UsageContext], Field(min_length=1)] | None = None
    jurisdiction: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    purpose: StrictStr | None = None
    usage: FHIRString | None = None
    copyright: StrictStr | None = None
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
    type: Literal['exposure', 'outcome', 'population']
    variableType: Literal['continuous', 'descriptive', 'dichotomous'] | None = None
    characteristic: Annotated[list[ResearchElementDefinitionCharacteristic], Field(min_length=1)]

    @model_validator(mode='after')
    def _check_choices(self) -> 'ResearchElementDefinition':
        _present = sum(1 for _f in ('subjectCodeableConcept', 'subjectReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('subject[x] allows at most one value')
        return self

class ResearchStudyArm(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString
    type: fhir_types.CodeableConcept | None = None
    description: FHIRString | None = None
class ResearchStudyObjective(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRString | None = None
    type: fhir_types.CodeableConcept | None = None
class ResearchStudy(DomainResourceModel):
    resourceType: Literal['ResearchStudy']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    title: FHIRString | None = None
    protocol: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    partOf: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    status: Literal['active', 'administratively-completed', 'approved', 'closed-to-accrual', 'closed-to-accrual-and-intervention', 'completed', 'disapproved', 'in-review', 'temporarily-closed-to-accrual', 'temporarily-closed-to-accrual-and-intervention', 'withdrawn']
    primaryPurposeType: fhir_types.CodeableConcept | None = None
    phase: fhir_types.CodeableConcept | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    focus: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    condition: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    contact: Annotated[list[fhir_types.ContactDetail], Field(min_length=1)] | None = None
    relatedArtifact: Annotated[list[fhir_types.RelatedArtifact], Field(min_length=1)] | None = None
    keyword: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    location: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    description: StrictStr | None = None
    enrollment: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    period: fhir_types.Period | None = None
    sponsor: fhir_types.Reference | None = None
    principalInvestigator: fhir_types.Reference | None = None
    site: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    reasonStopped: fhir_types.CodeableConcept | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    arm: Annotated[list[ResearchStudyArm], Field(min_length=1)] | None = None
    objective: Annotated[list[ResearchStudyObjective], Field(min_length=1)] | None = None

class ResearchSubject(DomainResourceModel):
    resourceType: Literal['ResearchSubject']
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    status: Literal['candidate', 'eligible', 'follow-up', 'ineligible', 'not-registered', 'off-study', 'on-study', 'on-study-intervention', 'on-study-observation', 'pending-on-study', 'potential-candidate', 'screening', 'withdrawn']
    period: fhir_types.Period | None = None
    study: fhir_types.Reference
    individual: fhir_types.Reference
    assignedArm: FHIRString | None = None
    actualArm: FHIRString | None = None
    consent: fhir_types.Reference | None = None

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
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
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
    serviceType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    specialty: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    actor: Annotated[list[fhir_types.Reference], Field(min_length=1)]
    planningHorizon: fhir_types.Period | None = None
    comment: FHIRString | None = None

class SearchParameterComponent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    definition: StrictStr
    expression: FHIRString
class SearchParameter(DomainResourceModel):
    resourceType: Literal['SearchParameter']
    url: StrictStr
    version: FHIRString | None = None
    name: FHIRString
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
    code: FHIRCode
    base: Annotated[list[FHIRCode], Field(min_length=1)]
    type: Literal['composite', 'date', 'number', 'quantity', 'reference', 'special', 'string', 'token', 'uri']
    expression: FHIRString | None = None
    xpath: FHIRString | None = None
    xpathUsage: Literal['distance', 'nearby', 'normal', 'other', 'phonetic'] | None = None
    target: Annotated[list[FHIRCode], Field(min_length=1)] | None = None
    multipleOr: StrictBool | None = None
    multipleAnd: StrictBool | None = None
    comparator: Annotated[list[Literal['ap', 'eb', 'eq', 'ge', 'gt', 'le', 'lt', 'ne', 'sa']], Field(min_length=1)] | None = None
    modifier: Annotated[list[Literal['above', 'below', 'contains', 'exact', 'identifier', 'in', 'missing', 'not', 'not-in', 'ofType', 'text', 'type']], Field(min_length=1)] | None = None
    chain: Annotated[list[FHIRString], Field(min_length=1)] | None = None
    component: Annotated[list[SearchParameterComponent], Field(min_length=1)] | None = None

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
    code: fhir_types.CodeableConcept | None = None
    orderDetail: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    quantityQuantity: fhir_types.Quantity | None = None
    quantityRatio: fhir_types.Ratio | None = None
    quantityRange: fhir_types.Range | None = None
    subject: fhir_types.Reference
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
    locationCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    locationReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    insurance: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    supportingInfo: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    specimen: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    bodySite: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    note: Annotated[list[fhir_types.Annotation], Field(min_length=1)] | None = None
    patientInstruction: FHIRString | None = None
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
    serviceType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    specialty: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    appointmentType: fhir_types.CodeableConcept | None = None
    schedule: fhir_types.Reference
    status: Literal['busy', 'busy-tentative', 'busy-unavailable', 'entered-in-error', 'free']
    start: FHIRInstant
    end: FHIRInstant
    overbooked: StrictBool | None = None
    comment: FHIRString | None = None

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
    bodySite: fhir_types.CodeableConcept | None = None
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
    procedure: fhir_types.CodeableConcept | None = None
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
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    description: FHIRString | None = None
    type: fhir_types.CodeableConcept | None = None
    capacity: fhir_types.SimpleQuantity | None = None
    specimenQuantity: fhir_types.SimpleQuantity | None = None
    additiveCodeableConcept: fhir_types.CodeableConcept | None = None
    additiveReference: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SpecimenContainer':
        _present = sum(1 for _f in ('additiveCodeableConcept', 'additiveReference',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('additive[x] allows at most one value')
        return self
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
    description: FHIRString | None = None
    capacity: fhir_types.SimpleQuantity | None = None
    minimumVolumeQuantity: fhir_types.SimpleQuantity | None = None
    minimumVolumeString: FHIRString | None = None
    additive: Annotated[list[SpecimenDefinitionTypeTestedContainerAdditive], Field(min_length=1)] | None = None
    preparation: FHIRString | None = None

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
    instruction: FHIRString | None = None
class SpecimenDefinitionTypeTested(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    isDerived: StrictBool | None = None
    type: fhir_types.CodeableConcept | None = None
    preference: Literal['alternate', 'preferred']
    container: SpecimenDefinitionTypeTestedContainer | None = None
    requirement: FHIRString | None = None
    retentionTime: fhir_types.Duration | None = None
    rejectionCriterion: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    handling: Annotated[list[SpecimenDefinitionTypeTestedHandling], Field(min_length=1)] | None = None
class SpecimenDefinition(DomainResourceModel):
    resourceType: Literal['SpecimenDefinition']
    identifier: fhir_types.Identifier | None = None
    typeCollected: fhir_types.CodeableConcept | None = None
    patientPreparation: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    timeAspect: FHIRString | None = None
    collection: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    typeTested: Annotated[list[SpecimenDefinitionTypeTested], Field(min_length=1)] | None = None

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
    keyword: Annotated[list[fhir_types.Coding], Field(min_length=1)] | None = None
    fhirVersion: Literal['0.0.80', '0.0.81', '0.0.82', '0.01', '0.05', '0.06', '0.11', '0.4.0', '0.5.0', '1.0.0', '1.0.1', '1.0.2', '1.1.0', '1.4.0', '1.6.0', '1.8.0', '3.0.0', '3.0.1', '3.0.2', '3.3.0', '3.5.0', '4.0.0', '4.0.1', '4.1.0', '4.3.0', '4.3.0-cibuild', '4.3.0-snapshot1'] | None = None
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

class StructureMapStructure(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    url: StrictStr
    mode: Literal['produced', 'queried', 'source', 'target']
    alias: FHIRString | None = None
    documentation: FHIRString | None = None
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
    defaultValueBase64Binary: StrictStr | None = None
    defaultValueBoolean: StrictBool | None = None
    defaultValueCanonical: StrictStr | None = None
    defaultValueCode: FHIRCode | None = None
    defaultValueDate: FHIRDate | None = None
    defaultValueDateTime: FHIRDateTime | None = None
    defaultValueDecimal: FHIRDecimal | None = None
    defaultValueId: FHIRId | None = None
    defaultValueInstant: FHIRInstant | None = None
    defaultValueInteger: FHIRInteger | None = None
    defaultValueMarkdown: StrictStr | None = None
    defaultValueOid: StrictStr | None = None
    defaultValuePositiveInt: FHIRPositiveInt | None = None
    defaultValueString: FHIRString | None = None
    defaultValueTime: FHIRTime | None = None
    defaultValueUnsignedInt: FHIRUnsignedInt | None = None
    defaultValueUri: StrictStr | None = None
    defaultValueUrl: StrictStr | None = None
    defaultValueUuid: StrictStr | None = None
    defaultValueAddress: fhir_types.Address | None = None
    defaultValueAge: fhir_types.Age | None = None
    defaultValueAnnotation: fhir_types.Annotation | None = None
    defaultValueAttachment: fhir_types.Attachment | None = None
    defaultValueCodeableConcept: fhir_types.CodeableConcept | None = None
    defaultValueCoding: fhir_types.Coding | None = None
    defaultValueContactPoint: fhir_types.ContactPoint | None = None
    defaultValueCount: fhir_types.Count | None = None
    defaultValueDistance: fhir_types.Distance | None = None
    defaultValueDuration: fhir_types.Duration | None = None
    defaultValueHumanName: fhir_types.HumanName | None = None
    defaultValueIdentifier: fhir_types.Identifier | None = None
    defaultValueMoney: fhir_types.Money | None = None
    defaultValuePeriod: fhir_types.Period | None = None
    defaultValueQuantity: fhir_types.Quantity | None = None
    defaultValueRange: fhir_types.Range | None = None
    defaultValueRatio: fhir_types.Ratio | None = None
    defaultValueReference: fhir_types.Reference | None = None
    defaultValueSampledData: fhir_types.SampledData | None = None
    defaultValueSignature: fhir_types.Signature | None = None
    defaultValueTiming: fhir_types.Timing | None = None
    defaultValueContactDetail: fhir_types.ContactDetail | None = None
    defaultValueContributor: fhir_types.Contributor | None = None
    defaultValueDataRequirement: fhir_types.DataRequirement | None = None
    defaultValueExpression: fhir_types.Expression | None = None
    defaultValueParameterDefinition: fhir_types.ParameterDefinition | None = None
    defaultValueRelatedArtifact: fhir_types.RelatedArtifact | None = None
    defaultValueTriggerDefinition: fhir_types.TriggerDefinition | None = None
    defaultValueUsageContext: fhir_types.UsageContext | None = None
    defaultValueDosage: fhir_types.Dosage | None = None
    defaultValueMeta: fhir_types.Meta | None = None
    element: FHIRString | None = None
    listMode: Literal['first', 'last', 'not_first', 'not_last', 'only_one'] | None = None
    variable: FHIRId | None = None
    condition: FHIRString | None = None
    check: FHIRString | None = None
    logMessage: FHIRString | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'StructureMapGroupRuleSource':
        _present = sum(1 for _f in ('defaultValueBase64Binary', 'defaultValueBoolean', 'defaultValueCanonical', 'defaultValueCode', 'defaultValueDate', 'defaultValueDateTime', 'defaultValueDecimal', 'defaultValueId', 'defaultValueInstant', 'defaultValueInteger', 'defaultValueMarkdown', 'defaultValueOid', 'defaultValuePositiveInt', 'defaultValueString', 'defaultValueTime', 'defaultValueUnsignedInt', 'defaultValueUri', 'defaultValueUrl', 'defaultValueUuid', 'defaultValueAddress', 'defaultValueAge', 'defaultValueAnnotation', 'defaultValueAttachment', 'defaultValueCodeableConcept', 'defaultValueCoding', 'defaultValueContactPoint', 'defaultValueCount', 'defaultValueDistance', 'defaultValueDuration', 'defaultValueHumanName', 'defaultValueIdentifier', 'defaultValueMoney', 'defaultValuePeriod', 'defaultValueQuantity', 'defaultValueRange', 'defaultValueRatio', 'defaultValueReference', 'defaultValueSampledData', 'defaultValueSignature', 'defaultValueTiming', 'defaultValueContactDetail', 'defaultValueContributor', 'defaultValueDataRequirement', 'defaultValueExpression', 'defaultValueParameterDefinition', 'defaultValueRelatedArtifact', 'defaultValueTriggerDefinition', 'defaultValueUsageContext', 'defaultValueDosage', 'defaultValueMeta',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('defaultValue[x] allows at most one value')
        return self
class StructureMapGroupRuleTargetParameter(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    valueId: FHIRId | None = None
    valueString: FHIRString | None = None
    valueBoolean: StrictBool | None = None
    valueInteger: FHIRInteger | None = None
    valueDecimal: FHIRDecimal | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'StructureMapGroupRuleTargetParameter':
        _present = sum(1 for _f in ('valueId', 'valueString', 'valueBoolean', 'valueInteger', 'valueDecimal',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('value[x] requires exactly one value')
        return self
class StructureMapGroupRuleTarget(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    context: FHIRId | None = None
    contextType: Literal['type', 'variable'] | None = None
    element: FHIRString | None = None
    variable: FHIRId | None = None
    listMode: Annotated[list[Literal['collate', 'first', 'last', 'share']], Field(min_length=1)] | None = None
    listRuleId: FHIRId | None = None
    transform: Literal['append', 'c', 'cast', 'cc', 'copy', 'cp', 'create', 'dateOp', 'escape', 'evaluate', 'id', 'pointer', 'qty', 'reference', 'translate', 'truncate', 'uuid'] | None = None
    parameter: Annotated[list[StructureMapGroupRuleTargetParameter], Field(min_length=1)] | None = None
class StructureMapGroupRuleDependent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRId
    variable: Annotated[list[FHIRString], Field(min_length=1)]
class StructureMapGroupRule(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    name: FHIRId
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
    typeMode: Literal['none', 'type-and-types', 'types']
    documentation: FHIRString | None = None
    input: Annotated[list[StructureMapGroupInput], Field(min_length=1)]
    rule: Annotated[list[StructureMapGroupRule], Field(min_length=1)]
class StructureMap(DomainResourceModel):
    resourceType: Literal['StructureMap']
    url: StrictStr
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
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
    structure: Annotated[list[StructureMapStructure], Field(min_length=1)] | None = None
    import_: Annotated[list[StrictStr], Field(min_length=1)] | None = Field(default=None, alias='import')
    group: Annotated[list[StructureMapGroup], Field(min_length=1)]

class SubscriptionChannel(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    type: Literal['email', 'message', 'rest-hook', 'sms', 'websocket']
    endpoint: StrictStr | None = None
    payload: FHIRCode | None = None
    header: Annotated[list[FHIRString], Field(min_length=1)] | None = None
class Subscription(DomainResourceModel):
    resourceType: Literal['Subscription']
    status: Literal['active', 'error', 'off', 'requested']
    contact: Annotated[list[fhir_types.ContactPoint], Field(min_length=1)] | None = None
    end: FHIRInstant | None = None
    reason: FHIRString
    criteria: FHIRString
    error: FHIRString | None = None
    channel: SubscriptionChannel

class SubscriptionStatusNotificationEvent(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    eventNumber: FHIRString
    timestamp: FHIRInstant | None = None
    focus: fhir_types.Reference | None = None
    additionalContext: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
class SubscriptionStatus(DomainResourceModel):
    resourceType: Literal['SubscriptionStatus']
    status: Literal['active', 'error', 'off', 'requested'] | None = None
    type: Literal['event-notification', 'handshake', 'heartbeat', 'query-event', 'query-status']
    eventsSinceSubscriptionStart: FHIRString | None = None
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
    modifier: Annotated[list[Literal['=', 'above', 'ap', 'below', 'eb', 'eq', 'ge', 'gt', 'in', 'le', 'lt', 'ne', 'not-in', 'of-type', 'sa']], Field(min_length=1)] | None = None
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
    approvalDate: FHIRDate | None = None
    lastReviewDate: FHIRDate | None = None
    effectivePeriod: fhir_types.Period | None = None
    resourceTrigger: Annotated[list[SubscriptionTopicResourceTrigger], Field(min_length=1)] | None = None
    eventTrigger: Annotated[list[SubscriptionTopicEventTrigger], Field(min_length=1)] | None = None
    canFilterBy: Annotated[list[SubscriptionTopicCanFilterBy], Field(min_length=1)] | None = None
    notificationShape: Annotated[list[SubscriptionTopicNotificationShape], Field(min_length=1)] | None = None

class SubstanceInstance(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: fhir_types.Identifier | None = None
    expiry: FHIRDateTime | None = None
    quantity: fhir_types.SimpleQuantity | None = None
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
    status: Literal['active', 'entered-in-error', 'inactive'] | None = None
    category: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    code: fhir_types.CodeableConcept
    description: FHIRString | None = None
    instance: Annotated[list[SubstanceInstance], Field(min_length=1)] | None = None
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
    property: Annotated[list[SubstanceDefinitionProperty], Field(min_length=1)] | None = None
    molecularWeight: Annotated[list[SubstanceDefinitionMolecularWeight], Field(min_length=1)] | None = None
    structure: SubstanceDefinitionStructure | None = None
    code: Annotated[list[SubstanceDefinitionCode], Field(min_length=1)] | None = None
    name: Annotated[list[SubstanceDefinitionName], Field(min_length=1)] | None = None
    relationship: Annotated[list[SubstanceDefinitionRelationship], Field(min_length=1)] | None = None
    sourceMaterial: SubstanceDefinitionSourceMaterial | None = None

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
    suppliedItem: SupplyDeliverySuppliedItem | None = None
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
    category: fhir_types.CodeableConcept | None = None
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    itemCodeableConcept: fhir_types.CodeableConcept | None = None
    itemReference: fhir_types.Reference | None = None
    quantity: fhir_types.Quantity
    parameter: Annotated[list[SupplyRequestParameter], Field(min_length=1)] | None = None
    occurrenceDateTime: FHIRDateTime | None = None
    occurrencePeriod: fhir_types.Period | None = None
    occurrenceTiming: fhir_types.Timing | None = None
    authoredOn: FHIRDateTime | None = None
    requester: fhir_types.Reference | None = None
    supplier: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    reasonCode: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    reasonReference: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    deliverFrom: fhir_types.Reference | None = None
    deliverTo: fhir_types.Reference | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'SupplyRequest':
        _present = sum(1 for _f in ('itemCodeableConcept', 'itemReference',) if getattr(self, _f) is not None)
        if _present != 1: raise ValueError('item[x] requires exactly one value')
        _present = sum(1 for _f in ('occurrenceDateTime', 'occurrencePeriod', 'occurrenceTiming',) if getattr(self, _f) is not None)
        if _present > 1: raise ValueError('occurrence[x] allows at most one value')
        return self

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
    valueReference: fhir_types.Reference | None = None
    valueSampledData: fhir_types.SampledData | None = None
    valueSignature: fhir_types.Signature | None = None
    valueTiming: fhir_types.Timing | None = None
    valueContactDetail: fhir_types.ContactDetail | None = None
    valueContributor: fhir_types.Contributor | None = None
    valueDataRequirement: fhir_types.DataRequirement | None = None
    valueExpression: fhir_types.Expression | None = None
    valueParameterDefinition: fhir_types.ParameterDefinition | None = None
    valueRelatedArtifact: fhir_types.RelatedArtifact | None = None
    valueTriggerDefinition: fhir_types.TriggerDefinition | None = None
    valueUsageContext: fhir_types.UsageContext | None = None
    valueDosage: fhir_types.Dosage | None = None
    valueMeta: fhir_types.Meta | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'TaskInput':
        _present = sum(1 for _f in ('valueBase64Binary', 'valueBoolean', 'valueCanonical', 'valueCode', 'valueDate', 'valueDateTime', 'valueDecimal', 'valueId', 'valueInstant', 'valueInteger', 'valueMarkdown', 'valueOid', 'valuePositiveInt', 'valueString', 'valueTime', 'valueUnsignedInt', 'valueUri', 'valueUrl', 'valueUuid', 'valueAddress', 'valueAge', 'valueAnnotation', 'valueAttachment', 'valueCodeableConcept', 'valueCoding', 'valueContactPoint', 'valueCount', 'valueDistance', 'valueDuration', 'valueHumanName', 'valueIdentifier', 'valueMoney', 'valuePeriod', 'valueQuantity', 'valueRange', 'valueRatio', 'valueReference', 'valueSampledData', 'valueSignature', 'valueTiming', 'valueContactDetail', 'valueContributor', 'valueDataRequirement', 'valueExpression', 'valueParameterDefinition', 'valueRelatedArtifact', 'valueTriggerDefinition', 'valueUsageContext', 'valueDosage', 'valueMeta',) if getattr(self, _f) is not None)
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
    valueReference: fhir_types.Reference | None = None
    valueSampledData: fhir_types.SampledData | None = None
    valueSignature: fhir_types.Signature | None = None
    valueTiming: fhir_types.Timing | None = None
    valueContactDetail: fhir_types.ContactDetail | None = None
    valueContributor: fhir_types.Contributor | None = None
    valueDataRequirement: fhir_types.DataRequirement | None = None
    valueExpression: fhir_types.Expression | None = None
    valueParameterDefinition: fhir_types.ParameterDefinition | None = None
    valueRelatedArtifact: fhir_types.RelatedArtifact | None = None
    valueTriggerDefinition: fhir_types.TriggerDefinition | None = None
    valueUsageContext: fhir_types.UsageContext | None = None
    valueDosage: fhir_types.Dosage | None = None
    valueMeta: fhir_types.Meta | None = None

    @model_validator(mode='after')
    def _check_choices(self) -> 'TaskOutput':
        _present = sum(1 for _f in ('valueBase64Binary', 'valueBoolean', 'valueCanonical', 'valueCode', 'valueDate', 'valueDateTime', 'valueDecimal', 'valueId', 'valueInstant', 'valueInteger', 'valueMarkdown', 'valueOid', 'valuePositiveInt', 'valueString', 'valueTime', 'valueUnsignedInt', 'valueUri', 'valueUrl', 'valueUuid', 'valueAddress', 'valueAge', 'valueAnnotation', 'valueAttachment', 'valueCodeableConcept', 'valueCoding', 'valueContactPoint', 'valueCount', 'valueDistance', 'valueDuration', 'valueHumanName', 'valueIdentifier', 'valueMoney', 'valuePeriod', 'valueQuantity', 'valueRange', 'valueRatio', 'valueReference', 'valueSampledData', 'valueSignature', 'valueTiming', 'valueContactDetail', 'valueContributor', 'valueDataRequirement', 'valueExpression', 'valueParameterDefinition', 'valueRelatedArtifact', 'valueTriggerDefinition', 'valueUsageContext', 'valueDosage', 'valueMeta',) if getattr(self, _f) is not None)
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
    statusReason: fhir_types.CodeableConcept | None = None
    businessStatus: fhir_types.CodeableConcept | None = None
    intent: Literal['filler-order', 'instance-order', 'option', 'order', 'original-order', 'plan', 'proposal', 'reflex-order', 'unknown']
    priority: Literal['asap', 'routine', 'stat', 'urgent'] | None = None
    code: fhir_types.CodeableConcept | None = None
    description: FHIRString | None = None
    focus: fhir_types.Reference | None = None
    for_: fhir_types.Reference | None = Field(default=None, alias='for')
    encounter: fhir_types.Reference | None = None
    executionPeriod: fhir_types.Period | None = None
    authoredOn: FHIRDateTime | None = None
    lastModified: FHIRDateTime | None = None
    requester: fhir_types.Reference | None = None
    performerType: Annotated[list[fhir_types.CodeableConcept], Field(min_length=1)] | None = None
    owner: fhir_types.Reference | None = None
    location: fhir_types.Reference | None = None
    reasonCode: fhir_types.CodeableConcept | None = None
    reasonReference: fhir_types.Reference | None = None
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
    version: FHIRString | None = None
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
    kind: Literal['capability', 'instance', 'requirements']
    software: TerminologyCapabilitiesSoftware | None = None
    implementation: TerminologyCapabilitiesImplementation | None = None
    lockedDate: StrictBool | None = None
    codeSystem: Annotated[list[TerminologyCapabilitiesCodeSystem], Field(min_length=1)] | None = None
    expansion: TerminologyCapabilitiesExpansion | None = None
    codeSearch: Literal['all', 'explicit'] | None = None
    validateCode: TerminologyCapabilitiesValidateCode | None = None
    translation: TerminologyCapabilitiesTranslation | None = None
    closure: TerminologyCapabilitiesClosure | None = None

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
class TestReportSetupActionAssert(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    result: Literal['error', 'fail', 'pass', 'skip', 'warning']
    message: StrictStr | None = None
    detail: FHIRString | None = None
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
    testScript: fhir_types.Reference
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
class TestScriptDestination(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    index: FHIRInteger
    profile: fhir_types.Coding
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
    resource: FHIRCode | None = None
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
    expression: FHIRString | None = None
    headerField: FHIRString | None = None
    minimumId: FHIRString | None = None
    navigationLinks: StrictBool | None = None
    operator: Literal['contains', 'empty', 'equals', 'eval', 'greaterThan', 'in', 'lessThan', 'notContains', 'notEmpty', 'notEquals', 'notIn'] | None = None
    path: FHIRString | None = None
    requestMethod: Literal['delete', 'get', 'head', 'options', 'patch', 'post', 'put'] | None = None
    requestURL: FHIRString | None = None
    resource: FHIRCode | None = None
    response: Literal['bad', 'conflict', 'created', 'forbidden', 'gone', 'methodNotAllowed', 'noContent', 'notFound', 'notModified', 'okay', 'preconditionFailed', 'unprocessable'] | None = None
    responseCode: FHIRString | None = None
    sourceId: FHIRId | None = None
    validateProfileId: FHIRId | None = None
    value: FHIRString | None = None
    warningOnly: StrictBool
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
    url: StrictStr
    identifier: fhir_types.Identifier | None = None
    version: FHIRString | None = None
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
    origin: Annotated[list[TestScriptOrigin], Field(min_length=1)] | None = None
    destination: Annotated[list[TestScriptDestination], Field(min_length=1)] | None = None
    metadata: TestScriptMetadata | None = None
    fixture: Annotated[list[TestScriptFixture], Field(min_length=1)] | None = None
    profile: Annotated[list[fhir_types.Reference], Field(min_length=1)] | None = None
    variable: Annotated[list[TestScriptVariable], Field(min_length=1)] | None = None
    setup: TestScriptSetup | None = None
    test: Annotated[list[TestScriptTest], Field(min_length=1)] | None = None
    teardown: TestScriptTeardown | None = None

class ValueSetComposeIncludeConceptDesignation(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    language: FHIRCode | None = None
    use: fhir_types.Coding | None = None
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
    op: Literal['=', 'descendent-of', 'exists', 'generalizes', 'in', 'is-a', 'is-not-a', 'not-in', 'regex']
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
class ValueSetCompose(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    lockedDate: FHIRDate | None = None
    inactive: StrictBool | None = None
    include: Annotated[list[ValueSetComposeInclude], Field(min_length=1)]
    exclude: Annotated[list[ValueSetComposeInclude], Field(min_length=1)] | None = None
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
    contains: Annotated[list[ValueSetExpansionContains], Field(min_length=1)] | None = None
class ValueSetExpansion(FHIRBaseModel):
    id: StrictStr | None = None
    extension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    modifierExtension: Annotated[list[fhir_types.Extension], Field(min_length=1)] | None = None
    identifier: StrictStr | None = None
    timestamp: FHIRDateTime
    total: FHIRInteger | None = None
    offset: FHIRInteger | None = None
    parameter: Annotated[list[ValueSetExpansionParameter], Field(min_length=1)] | None = None
    contains: Annotated[list[ValueSetExpansionContains], Field(min_length=1)] | None = None
class ValueSet(DomainResourceModel):
    resourceType: Literal['ValueSet']
    url: StrictStr | None = None
    identifier: Annotated[list[fhir_types.Identifier], Field(min_length=1)] | None = None
    version: FHIRString | None = None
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
    compose: ValueSetCompose | None = None
    expansion: ValueSetExpansion | None = None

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
    status: Literal['attested', 'in-process', 'req-revalid', 'reval-fail', 'val-fail', 'validated']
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
    'AdministrableProductDefinition': AdministrableProductDefinition,
    'AdverseEvent': AdverseEvent,
    'AllergyIntolerance': AllergyIntolerance,
    'Appointment': Appointment,
    'AppointmentResponse': AppointmentResponse,
    'AuditEvent': AuditEvent,
    'Basic': Basic,
    'Binary': Binary,
    'BiologicallyDerivedProduct': BiologicallyDerivedProduct,
    'BodyStructure': BodyStructure,
    'Bundle': Bundle,
    'CapabilityStatement': CapabilityStatement,
    'CarePlan': CarePlan,
    'CareTeam': CareTeam,
    'CatalogEntry': CatalogEntry,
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
    'Consent': Consent,
    'Contract': Contract,
    'Coverage': Coverage,
    'CoverageEligibilityRequest': CoverageEligibilityRequest,
    'CoverageEligibilityResponse': CoverageEligibilityResponse,
    'DetectedIssue': DetectedIssue,
    'Device': Device,
    'DeviceDefinition': DeviceDefinition,
    'DeviceMetric': DeviceMetric,
    'DeviceRequest': DeviceRequest,
    'DeviceUseStatement': DeviceUseStatement,
    'DiagnosticReport': DiagnosticReport,
    'DocumentManifest': DocumentManifest,
    'DocumentReference': DocumentReference,
    'Encounter': Encounter,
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
    'Goal': Goal,
    'GraphDefinition': GraphDefinition,
    'Group': Group,
    'GuidanceResponse': GuidanceResponse,
    'HealthcareService': HealthcareService,
    'ImagingStudy': ImagingStudy,
    'Immunization': Immunization,
    'ImmunizationEvaluation': ImmunizationEvaluation,
    'ImmunizationRecommendation': ImmunizationRecommendation,
    'ImplementationGuide': ImplementationGuide,
    'Ingredient': Ingredient,
    'InsurancePlan': InsurancePlan,
    'Invoice': Invoice,
    'Library': Library,
    'Linkage': Linkage,
    'List': List,
    'Location': Location,
    'ManufacturedItemDefinition': ManufacturedItemDefinition,
    'Measure': Measure,
    'MeasureReport': MeasureReport,
    'Media': Media,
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
    'RequestGroup': RequestGroup,
    'ResearchDefinition': ResearchDefinition,
    'ResearchElementDefinition': ResearchElementDefinition,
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
    'SupplyDelivery': SupplyDelivery,
    'SupplyRequest': SupplyRequest,
    'Task': Task,
    'TerminologyCapabilities': TerminologyCapabilities,
    'TestReport': TestReport,
    'TestScript': TestScript,
    'ValueSet': ValueSet,
    'VerificationResult': VerificationResult,
    'VisionPrescription': VisionPrescription,
}
Account.model_rebuild()
ActivityDefinition.model_rebuild()
AdministrableProductDefinition.model_rebuild()
AdverseEvent.model_rebuild()
AllergyIntolerance.model_rebuild()
Appointment.model_rebuild()
AppointmentResponse.model_rebuild()
AuditEvent.model_rebuild()
Basic.model_rebuild()
Binary.model_rebuild()
BiologicallyDerivedProduct.model_rebuild()
BodyStructure.model_rebuild()
Bundle.model_rebuild()
CapabilityStatement.model_rebuild()
CarePlan.model_rebuild()
CareTeam.model_rebuild()
CatalogEntry.model_rebuild()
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
Consent.model_rebuild()
Contract.model_rebuild()
Coverage.model_rebuild()
CoverageEligibilityRequest.model_rebuild()
CoverageEligibilityResponse.model_rebuild()
DetectedIssue.model_rebuild()
Device.model_rebuild()
DeviceDefinition.model_rebuild()
DeviceMetric.model_rebuild()
DeviceRequest.model_rebuild()
DeviceUseStatement.model_rebuild()
DiagnosticReport.model_rebuild()
DocumentManifest.model_rebuild()
DocumentReference.model_rebuild()
Encounter.model_rebuild()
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
Goal.model_rebuild()
GraphDefinition.model_rebuild()
Group.model_rebuild()
GuidanceResponse.model_rebuild()
HealthcareService.model_rebuild()
ImagingStudy.model_rebuild()
Immunization.model_rebuild()
ImmunizationEvaluation.model_rebuild()
ImmunizationRecommendation.model_rebuild()
ImplementationGuide.model_rebuild()
Ingredient.model_rebuild()
InsurancePlan.model_rebuild()
Invoice.model_rebuild()
Library.model_rebuild()
Linkage.model_rebuild()
List.model_rebuild()
Location.model_rebuild()
ManufacturedItemDefinition.model_rebuild()
Measure.model_rebuild()
MeasureReport.model_rebuild()
Media.model_rebuild()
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
RequestGroup.model_rebuild()
ResearchDefinition.model_rebuild()
ResearchElementDefinition.model_rebuild()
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
SupplyDelivery.model_rebuild()
SupplyRequest.model_rebuild()
Task.model_rebuild()
TerminologyCapabilities.model_rebuild()
TestReport.model_rebuild()
TestScript.model_rebuild()
ValueSet.model_rebuild()
VerificationResult.model_rebuild()
VisionPrescription.model_rebuild()
