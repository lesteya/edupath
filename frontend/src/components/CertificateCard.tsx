import React from "react";

interface Props {
  serialNumber: string;
  courseTitle: string;
  issuedAt: string;
  verificationHash: string;
}

export const CertificateCard: React.FC<Props> = ({
  serialNumber,
  courseTitle,
  issuedAt,
  verificationHash,
}) => {
  return (
    <article className="cert-card">
      <span className="cert-card__eyebrow">Certificate of Completion</span>
      <h2>{courseTitle}</h2>
      <p>Serial: <code>{serialNumber}</code></p>
      <p>Issued: {issuedAt.slice(0, 10)}</p>
      <small className="cert-card__hash">SHA-256: {verificationHash.slice(0, 24)}...</small>
    </article>
  );
};
